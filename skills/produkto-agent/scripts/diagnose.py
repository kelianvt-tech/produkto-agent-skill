#!/usr/bin/env python3
"""Explain why the company loses discovery prompts, from cited pages and the company's own pages.

    python3 diagnose.py <folder> [--fetch 12] [--prompts 8]

Reads company.json, answers.jsonl and score.json. For lost discovery prompts it
classifies cited pages, checks a bounded set of those pages for competitor and
company names, matches an existing company page when one already covers the
prompt, and writes diagnosis.json plus diagnosis.md. It does not invent a gap
when a page could not be read. Standard library only.
"""
import argparse
import json
import os
import re
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from company import get, host_of, load_company, text as html_text  # noqa: E402
from score import host, mentioned_in, names_of, competitor_map, load_rows, prompt_text, is_named_prompt  # noqa: E402

STOP = {
    'a', 'an', 'the', 'for', 'to', 'of', 'and', 'or', 'in', 'on', 'with', 'vs', 'best',
    'what', 'which', 'how', 'is', 'are', 'do', 'does', 'my', 'our', 'a',
}
LIST_HINT = re.compile(r'best|top[- ]?\d|alternatives?|compare|versus|/vs[-/]|review', re.I)
THREAD_HOSTS = ('reddit.com', 'news.ycombinator.com', 'stackoverflow.com', 'stackexchange.com',
                'quora.com', 'indiehackers.com')
VIDEO_HOSTS = ('youtube.com', 'youtu.be', 'vimeo.com')
REVIEW_HOSTS = ('g2.com', 'capterra.com', 'trustradius.com', 'gartner.com', 'getapp.com',
                'softwareadvice.com', 'producthunt.com')


def tokens(text):
    return [t for t in re.findall(r'[a-z0-9]+', (text or '').lower()) if t not in STOP and len(t) > 2]


def classify(url, own, rivals):
    h = host(url)
    path = urllib.parse.urlsplit(url).path.lower()
    if own and (h == own or h.endswith('.' + own)):
        return 'own'
    for meta in rivals.values():
        d = host(meta.get('domain') or '')
        if d and (h == d or h.endswith('.' + d)):
            return 'competitor'
    if any(h == x or h.endswith('.' + x) for x in VIDEO_HOSTS):
        return 'video'
    if any(h == x or h.endswith('.' + x) for x in THREAD_HOSTS):
        return 'thread'
    if any(h == x or h.endswith('.' + x) for x in REVIEW_HOSTS):
        return 'review'
    if LIST_HINT.search(path) or LIST_HINT.search(url):
        return 'list'
    return 'other'


def lost_answers(score, rows, names):
    by_id = {}
    for s in score.get('by_answer') or []:
        if s.get('named_prompt'):
            continue
        lost = (s.get('recommended') is False) or (s.get('recommended') is None and not s.get('mentioned'))
        if lost:
            by_id[s.get('id') or s.get('prompt')] = s
    out = []
    for r in rows:
        if is_named_prompt(r, names):
            continue
        key = r.get('id') or prompt_text(r)
        if key in by_id or (r.get('id') in by_id):
            out.append((by_id.get(key) or by_id.get(r.get('id')), r))
    if not out:
        for r in rows:
            if is_named_prompt(r, names):
                continue
            text = r.get('text') or ''
            named = mentioned_in(text, names)[0] if text else bool(r.get('company_named') or r.get('store_named'))
            if not named:
                out.append(({'prompt': prompt_text(r), 'id': r.get('id'), 'mentioned': False,
                             'competitors_mentioned': []}, r))
    return out


def match_own_page(prompt, pages):
    want = set(tokens(prompt))
    if not want:
        return None
    best, score_n = None, 0
    for p in pages or []:
        blob = ' '.join([p.get('url') or '', p.get('title') or '', p.get('h1') or '',
                         p.get('kind') or '', (p.get('text') or '')[:400]])
        hit = len(want & set(tokens(blob)))
        if hit > score_n:
            best, score_n = p, hit
    if best and score_n >= 2:
        return {'url': best.get('url'), 'title': best.get('title'), 'kind': best.get('kind'),
                'overlap': score_n, 'action': 'improve'}
    return None


def read_cited(url):
    s, final, body = get(url)
    page = {'url': url, 'final_url': final, 'status': s, 'read': s == 200 and '<' in (body or '')}
    if page['read']:
        page['text'] = html_text(body, 2500)
        page['title'] = ''
        m = re.search(r'<title[^>]*>(.*?)</title>', body or '', re.S | re.I)
        if m:
            page['title'] = html_text(m.group(1), 200)
    else:
        page['text'] = ''
        page['note'] = 'Could not read this page (HTTP %s).' % s
    return page


def names_on(page_text, names):
    hit, _, _ = mentioned_in(page_text or '', names)
    return hit


def gap_for(prompt, own_page, cited_notes, company):
    bits = []
    if own_page:
        bits.append('An existing page already covers this prompt: %s. Improve that page rather than writing a second one.' % own_page['url'])
    else:
        bits.append('No existing company page clearly covers this prompt.')
    missing = [c for c in cited_notes if c.get('competitors_named') and not c.get('company_named')]
    if missing:
        bits.append('Cited pages that name competitors and not %s: %s.' % (
            company, ', '.join(c['url'] for c in missing[:4])))
    unread = [c for c in cited_notes if not c.get('read')]
    if unread:
        bits.append('Could not read: %s.' % ', '.join(c['url'] for c in unread[:3]))
    if not cited_notes:
        bits.append('This lost prompt cited no pages that could be checked.')
    return ' '.join(bits)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('folder')
    ap.add_argument('--fetch', type=int, default=12, help='max cited pages to read (default 12)')
    ap.add_argument('--prompts', type=int, default=8, help='max lost prompts to diagnose (default 8)')
    args = ap.parse_args(argv)

    folder = args.folder
    profile = load_company(folder)
    company, names, own = names_of(profile)
    rivals = competitor_map(profile)
    try:
        score = json.load(open(os.path.join(folder, 'score.json')))
    except (OSError, ValueError):
        score = {}
    rows = load_rows(folder)
    lost = lost_answers(score, rows, names)[:max(args.prompts, 0)]

    cited_index = {}
    for scored, row in lost:
        for u in row.get('cited') or []:
            cited_index.setdefault(u, {'url': u, 'kind': classify(u, own, rivals), 'prompts': []})
            pid = row.get('id') or prompt_text(row)
            if pid not in cited_index[u]['prompts']:
                cited_index[u]['prompts'].append(pid)

    fetch_list = [c for c in cited_index.values() if c['kind'] != 'own']
    fetch_list.sort(key=lambda c: (-len(c['prompts']), c['url']))
    fetched = {}
    for item in fetch_list[:max(args.fetch, 0)]:
        page = read_cited(item['url'])
        rival_names = []
        for rival, meta in rivals.items():
            if names_on(page.get('text'), [rival] + list(meta.get('aliases') or [])):
                rival_names.append(rival)
        fetched[item['url']] = {
            'url': item['url'],
            'kind': item['kind'],
            'status': page['status'],
            'read': page['read'],
            'title': page.get('title') or '',
            'company_named': names_on(page.get('text'), names) if page['read'] else None,
            'competitors_named': rival_names,
            'note': page.get('note'),
            'prompts': item['prompts'],
        }

    diagnoses = []
    pages = profile.get('pages') or []
    for scored, row in lost:
        prompt = prompt_text(row) or (scored or {}).get('prompt') or ''
        own_page = match_own_page(prompt, pages)
        notes = []
        for u in row.get('cited') or []:
            if u in fetched:
                notes.append(fetched[u])
            else:
                notes.append({'url': u, 'kind': classify(u, own, rivals), 'read': False,
                              'company_named': None, 'competitors_named': [],
                              'note': 'Not fetched: outside the bounded page set.'})
        diagnoses.append({
            'id': row.get('id'),
            'prompt': prompt,
            'mentioned': (scored or {}).get('mentioned'),
            'recommended': (scored or {}).get('recommended'),
            'competitors_in_answer': (scored or {}).get('competitors_mentioned') or [],
            'own_page': own_page,
            'cited': notes,
            'gap': gap_for(prompt, own_page, notes, company or 'the company'),
        })

    mention_gap = [f for f in fetched.values()
                   if f.get('read') and f.get('competitors_named') and not f.get('company_named')]
    out = {
        'company': company,
        'lost_prompts': len(diagnoses),
        'pages_read': sum(1 for f in fetched.values() if f.get('read')),
        'pages_unread': sum(1 for f in fetched.values() if not f.get('read')),
        'mention_gap': mention_gap,
        'diagnoses': diagnoses,
        'fetch_cap': args.fetch,
        'prompt_cap': args.prompts,
    }
    json.dump(out, open(os.path.join(folder, 'diagnosis.json'), 'w'), indent=1, ensure_ascii=False)

    L = ['# Diagnosis: why the company loses', '',
         'Lost discovery prompts checked: %d. Cited pages read: %d. Unread: %d.' % (
             out['lost_prompts'], out['pages_read'], out['pages_unread']),
         'Scope is bounded: at most %d lost prompts and %d cited pages.' % (args.prompts, args.fetch),
         '']
    if mention_gap:
        L += ['## Pages that name competitors and not the company', '']
        for f in mention_gap:
            L.append('- %s (%s): names %s. Cited on %s.' % (
                f['url'], f['kind'], ', '.join(f['competitors_named']), ', '.join(f['prompts'])))
        L.append('')
    L += ['## Each lost prompt', '']
    for d in diagnoses:
        L.append('### %s' % (d['prompt'] or d['id'] or 'prompt'))
        L.append(d['gap'])
        if d['own_page']:
            L.append('Existing page: %s (%s).' % (d['own_page']['url'], d['own_page'].get('title') or 'untitled'))
        L.append('')
    if not diagnoses:
        L.append('No lost discovery prompts were available to diagnose.')
    open(os.path.join(folder, 'diagnosis.md'), 'w').write('\n'.join(L) + '\n')
    print('Diagnosed %d lost prompts. Read %d cited pages.' % (out['lost_prompts'], out['pages_read']))
    print('Wrote', os.path.join(folder, 'diagnosis.md'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
