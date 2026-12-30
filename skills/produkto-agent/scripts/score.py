#!/usr/bin/env python3
"""Score answers in <folder>/answers.jsonl and write score.md plus score.json.

    python3 score.py <folder>

Reads company.json, or store.json from older runs. Discovery prompts (those that
do not contain the company name or an alias) drive the main score. Named prompts
are reported separately. Mentioned, recommended, and own site cited are counted
apart. Older rows that use store_named / store_position still score.
"""
import collections
import json
import os
import re
import sys
import urllib.parse

URL_RE = re.compile(r'https?://[^\s)\]>\"\'<]+')
LABEL_RE = re.compile(
    r'[(\[]\s*((?:www\.)?[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{2,})(?:/[^\s)\]]*)?\s*[)\]]', re.I)
SENTENCE_RE = re.compile(r'(?<=[.!?])\s+|\n')


def host(url):
    raw = url if '://' in (url or '') else 'https://' + (url or '')
    h = (urllib.parse.urlsplit(raw).hostname or url or '').lower()
    return h[4:] if h.startswith('www.') else h


def owned(domain, own):
    return bool(domain) and bool(own) and (domain == own or domain.endswith('.' + own))


def load_profile(folder):
    for name in ('company.json', 'store.json'):
        try:
            return json.load(open(os.path.join(folder, name)))
        except (OSError, ValueError):
            continue
    return {}


def names_of(profile):
    name = (profile.get('name') or '').strip()
    aliases = [a.strip() for a in (profile.get('aliases') or []) if str(a).strip()]
    origin = host(profile.get('origin') or profile.get('domain') or '')
    out = []
    for n in [name] + aliases + ([origin] if origin else []):
        if n and n.lower() not in {x.lower() for x in out}:
            out.append(n)
    return name, out, origin


def competitor_map(profile):
    raw = profile.get('competitors') or {}
    out = {}
    if isinstance(raw, list):
        for item in raw:
            if isinstance(item, str):
                out[item] = {'aliases': [], 'domain': ''}
            elif isinstance(item, dict) and item.get('name'):
                out[item['name']] = {'aliases': item.get('aliases') or [], 'domain': item.get('domain') or ''}
    elif isinstance(raw, dict):
        for name, val in raw.items():
            if isinstance(val, str):
                out[name] = {'aliases': [], 'domain': val}
            elif isinstance(val, dict):
                out[name] = {'aliases': val.get('aliases') or [], 'domain': val.get('domain') or ''}
            else:
                out[name] = {'aliases': [], 'domain': ''}
    return out


def collision_terms(profile):
    terms = []
    for e in profile.get('not_confused_with') or []:
        if isinstance(e, str):
            terms.append(e)
        elif isinstance(e, dict):
            terms += [e.get('name') or '', e.get('domain') or ''] + list(e.get('terms') or [])
    return [t.strip().lower() for t in terms if t and str(t).strip()]


def name_rx(name):
    return re.compile(r'(?<![\w.-])' + re.escape(name) + r'(?![\w-])', re.I)


def prose_of(text):
    prose = URL_RE.sub(lambda m: ' ' * len(m.group(0)), text or '')
    labels = [m.group(1) for m in LABEL_RE.finditer(prose)]
    prose = LABEL_RE.sub(lambda m: ' ' * len(m.group(0)), prose)
    return prose, labels


def sentence_at(text, pos):
    start = 0
    for m in SENTENCE_RE.finditer(text):
        if m.end() <= pos:
            start = m.end()
        elif m.start() >= pos:
            return text[start:m.start()]
    return text[start:]


def mentioned_in(text, names, collisions=None):
    if not text:
        return False, None, []
    prose, _ = prose_of(text)
    hits, skipped = [], []
    for name in names:
        if not name:
            continue
        for m in name_rx(name).finditer(prose):
            sent = sentence_at(prose, m.start())
            if collisions and any(t in sent.lower() for t in collisions):
                skipped.append(sent.strip()[:140])
                continue
            hits.append(m.start())
    if not hits:
        return False, None, skipped
    return True, min(hits), skipped


def prompt_text(row):
    return (row.get('prompt') or row.get('question') or '').strip()


def is_named_prompt(row, names):
    if row.get('named_prompt') or str(row.get('id') or '').startswith('b'):
        return True
    q = prompt_text(row).lower()
    return any(n and n.lower() in q for n in names if len(n) >= 3)


def cited_hosts(row):
    urls = list(row.get('cited') or [])
    if row.get('text'):
        urls += URL_RE.findall(row['text'])
        _, labels = prose_of(row['text'])
        urls += labels
    hosts = []
    for u in urls:
        h = host(u.rstrip('.,;:'))
        if h:
            hosts.append(h)
    return hosts, urls


def flag_named(row):
    if 'company_named' in row:
        return bool(row.get('company_named'))
    if 'store_named' in row:
        return bool(row.get('store_named'))
    return None


def flag_position(row):
    if row.get('company_position') is not None:
        return row.get('company_position')
    return row.get('store_position')


def recommended_list(row):
    rec = row.get('recommended')
    if isinstance(rec, list):
        return rec
    if row.get('company_recommended') is True:
        return [row.get('company_name') or 'company']
    return None


def load_rows(folder):
    rows = []
    path = os.path.join(folder, 'answers.jsonl')
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    answers_dir = os.path.join(folder, 'answers')
    if os.path.isdir(answers_dir):
        known = {(r.get('engine'), r.get('id'), r.get('sample') or 1) for r in rows}
        for engine in sorted(os.listdir(answers_dir)):
            edir = os.path.join(answers_dir, engine)
            if not os.path.isdir(edir):
                continue
            for fname in sorted(os.listdir(edir)):
                if not fname.endswith(('.md', '.txt')):
                    continue
                stem = os.path.splitext(fname)[0]
                sample = 1
                m = re.match(r'^([pb]\d+)(?:-s(\d+))?$', stem)
                pid = m.group(1) if m else stem
                if m and m.group(2):
                    sample = int(m.group(2))
                key = (engine if engine != 'claude' else 'claude-isolated', pid, sample)
                if any(r.get('id') == pid and (r.get('sample') or 1) == sample for r in rows):
                    continue
                text = open(os.path.join(edir, fname), encoding='utf-8', errors='replace').read()
                rows.append({
                    'id': pid, 'question': '', 'prompt': '', 'engine': engine,
                    'sample': sample, 'text': text, 'cited': URL_RE.findall(text),
                    'named_prompt': pid.startswith('b'),
                })
    return rows


def rate(n, d):
    return {'count': n, 'of': d, 'pct': round(n / d * 100, 1) if d else 0}


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    folder = sys.argv[1]
    profile = load_profile(folder)
    company, names, own = names_of(profile)
    collisions = collision_terms(profile)
    rivals = competitor_map(profile)
    rows = load_rows(folder)

    scored = []
    for r in rows:
        text = r.get('text') or ''
        named_flag = flag_named(r)
        skipped = []
        if named_flag is None and text:
            named_flag, _, skipped = mentioned_in(text, names, collisions)
        elif named_flag is None:
            named_flag = False
        hosts, urls = cited_hosts(r)
        own_cited = any(owned(h, own) for h in hosts) or bool(r.get('site_linked') or r.get('own_site_cited'))
        rec = recommended_list(r)
        rec_hit = None
        if isinstance(rec, list):
            rec_hit = any(mentioned_in(x, names)[0] or x.strip().lower() in {n.lower() for n in names} for x in rec)
            if rec_hit:
                named_flag = True
        rival_hits = []
        blob = text or ' '.join((n.get('brand') or '') for n in (r.get('named') or []))
        for rival, meta in rivals.items():
            rnames = [rival] + list(meta.get('aliases') or [])
            if mentioned_in(blob, rnames)[0] or any((n.get('brand') or '').lower() == rival.lower() for n in (r.get('named') or [])):
                rival_hits.append(rival)
        if not rivals:
            for n in r.get('named') or []:
                b = (n.get('brand') or '').strip()
                if b and b.lower() not in {x.lower() for x in names}:
                    rival_hits.append(b)
        named_prompt = is_named_prompt(r, names)
        scored.append({
            'id': r.get('id'),
            'prompt': prompt_text(r),
            'engine': r.get('engine', 'claude-isolated'),
            'sample': r.get('sample') or 1,
            'named_prompt': named_prompt,
            'mentioned': bool(named_flag),
            'recommended': rec_hit,
            'recommended_list': rec,
            'own_site_cited': own_cited,
            'position': flag_position(r),
            'competitors_mentioned': rival_hits,
            'cited_hosts': sorted(set(hosts)),
            'collisions_skipped': skipped,
            'wrong': r.get('wrong'),
        })

    discovery = [s for s in scored if not s['named_prompt']]
    named_rows = [s for s in scored if s['named_prompt']]
    labelled = [s for s in discovery if s['recommended'] is not None]

    mention_n = sum(1 for s in discovery if s['mentioned'])
    cite_n = sum(1 for s in discovery if s['own_site_cited'])
    rec_n = sum(1 for s in labelled if s['recommended'])
    rec_first = sum(1 for s in labelled if s['recommended'] and (s['recommended_list'] or [None])[:1]
                    and mentioned_in(str((s['recommended_list'] or [''])[0]), names)[0])

    rival_counts = collections.Counter()
    for s in discovery:
        for b in s['competitors_mentioned']:
            rival_counts[b] += 1
        if isinstance(s['recommended_list'], list):
            already = {x.lower() for x in s['competitors_mentioned']}
            for b in s['recommended_list']:
                name_b = str(b).strip()
                if name_b and not mentioned_in(name_b, names)[0] and name_b.lower() not in already:
                    rival_counts[name_b] += 1
                    already.add(name_b.lower())
    rec_share = collections.Counter()
    rec_total = 0
    for s in labelled:
        for b in s['recommended_list'] or []:
            rec_share[str(b)] += 1
            rec_total += 1

    sites = collections.Counter(h for s in discovery for h in set(s['cited_hosts']) if h)
    by_prompt = collections.OrderedDict()
    for s in discovery:
        key = s['id'] or s['prompt']
        by_prompt.setdefault(key, []).append(s)

    samples = []
    for key, group in by_prompt.items():
        samples.append({
            'id': key,
            'prompt': group[0]['prompt'],
            'samples': len(group),
            'mentioned': sum(1 for g in group if g['mentioned']),
            'recommended': sum(1 for g in group if g['recommended']),
            'own_site_cited': sum(1 for g in group if g['own_site_cited']),
            'disagree': len({g['mentioned'] for g in group}) > 1,
        })

    out = {
        'company': company,
        'answers': len(scored),
        'discovery_answers': len(discovery),
        'named_prompt_answers': len(named_rows),
        'mentioned': rate(mention_n, len(discovery)),
        'recommended': rate(rec_n, len(labelled)) if labelled else None,
        'recommended_labelled': '%d/%d' % (len(labelled), len(discovery)),
        'own_site_cited': rate(cite_n, len(discovery)),
        'recommended_first': rec_first if labelled else None,
        'store_named': mention_n,
        'company_named': mention_n,
        'rate': round(mention_n / len(discovery) * 100, 1) if discovery else 0,
        'share_of_voice': ({b: round(c / rec_total * 100, 1) for b, c in rec_share.most_common() if c > 0}
                           if rec_total else {}),
        'competitors': [(b, c) for b, c in rival_counts.most_common(15) if c > 0],
        'sites': sites.most_common(15),
        'samples': samples,
        'named_prompts': {
            'mentioned': rate(sum(1 for s in named_rows if s['mentioned']), len(named_rows)),
            'own_site_cited': rate(sum(1 for s in named_rows if s['own_site_cited']), len(named_rows)),
        },
        'by_answer': scored,
        'engines': sorted({s['engine'] for s in scored}),
    }
    json.dump(out, open(os.path.join(folder, 'score.json'), 'w'), indent=1, ensure_ascii=False)

    L = ['# Score', '',
         'Discovery prompts only (prompts that contain the company name are listed apart).',
         '%s was mentioned in **%d of %d discovery answers**.' % (company or 'The company', mention_n, len(discovery)),
         'Own site cited in **%d of %d discovery answers**.' % (cite_n, len(discovery))]
    if labelled:
        L.append('Recommended in **%d of %d labelled discovery answers**.' % (rec_n, len(labelled)))
    else:
        L.append('Recommended: not labelled yet. Read each answer and fill `recommended` before treating this as a recommendation score.')
    if named_rows:
        L.append('Named prompts (kept out of the discovery score): mentioned in %d of %d.' % (
            out['named_prompts']['mentioned']['count'], len(named_rows)))
    L += ['', '## Competitors named on discovery prompts', '', '| Company | Answers |', '|---|---|']
    L += ['| %s | %d |' % (b, c) for b, c in out['competitors']] or ['| none recorded | 0 |']
    if rec_share:
        L += ['', '## Recommendation share', '', '| Company | Share |', '|---|---|']
        L += ['| %s | %s%% |' % (b, out['share_of_voice'][b]) for b in out['share_of_voice']]
    L += ['', '## Sites cited most', '', '| Site | Answers |', '|---|---|']
    L += ['| %s | %d |' % (s, c) for s, c in out['sites']]
    L += ['', '## Each discovery prompt', '',
          '| Prompt | Samples | Mentioned | Recommended | Own site cited |', '|---|---|---|---|---|']
    for s in samples:
        L.append('| %s | %d | %d | %s | %d |' % (
            s['prompt'] or s['id'], s['samples'], s['mentioned'],
            s['recommended'] if labelled else 'unlabelled', s['own_site_cited']))
    engines = ', '.join(out['engines']) or 'none'
    L += ['', 'Measured with %s. One sample is a hint. Counts are discovery answers unless marked otherwise.' % engines]
    open(os.path.join(folder, 'score.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[:7]))
    print('Wrote', os.path.join(folder, 'score.md'))


if __name__ == '__main__':
    main()
