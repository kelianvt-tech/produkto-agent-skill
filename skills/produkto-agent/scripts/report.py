#!/usr/bin/env python3
"""Write report.md from the measured files in a run folder.

    python3 report.py <folder>

Uses company.json, score.json, diagnosis.json, site-check.json, answers.jsonl
and collect-status.json. Does not invent scores or answers. Missing pieces are
named as missing.
"""
import json
import os
import re
import sys


def load(folder, name, default=None):
    try:
        return json.load(open(os.path.join(folder, name)))
    except (OSError, ValueError):
        return default if default is not None else {}


def load_rows(folder):
    rows = []
    path = os.path.join(folder, 'answers.jsonl')
    if not os.path.exists(path):
        return rows
    for line in open(path, encoding='utf-8'):
        line = line.strip()
        if line:
            rows.append(json.loads(line))
    return rows


def draft_files(folder):
    fixes = os.path.join(folder, 'fixes')
    if not os.path.isdir(fixes):
        return []
    return sorted(n for n in os.listdir(fixes) if not n.startswith('.'))


def draft_for(action, drafts, hints=()):
    blob = ' '.join([action] + [str(h) for h in hints]).lower().replace('-', ' ').replace('/', ' ')
    words = set(re.findall(r'[a-z0-9]+', blob))
    for name in drafts:
        stem = os.path.splitext(name)[0].lower()
        parts = [p for p in re.split(r'[-_]', stem) if len(p) > 3 and p not in ('edit', 'page', 'draft', 'offsite')]
        if parts and sum(1 for p in parts if p in words) >= min(2, len(parts)):
            return name
        if name == 'offsite.md' and ('ask ' in action.lower() or 'pitch' in action.lower()):
            return name
    return ''


def loss_reason(row):
    if row.get('recommended') is False:
        if row.get('own_site_cited') and not row.get('mentioned'):
            return 'Cited, not recommended'
        if row.get('mentioned'):
            return 'Named, not recommended'
        return 'Not mentioned'
    if row.get('recommended') is None and not row.get('mentioned'):
        return 'Not mentioned'
    if row.get('recommended') is False or (row.get('recommended') is None and row.get('mentioned')):
        return 'Named, not recommended'
    return None


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    folder = sys.argv[1]
    company = load(folder, 'company.json') or load(folder, 'store.json')
    score = load(folder, 'score.json')
    site = load(folder, 'site-check.json')
    diagnosis = load(folder, 'diagnosis.json')
    status = load(folder, 'collect-status.json')
    rows = load_rows(folder)
    name = company.get('name') or company.get('origin') or 'The company'
    mentioned = (score.get('mentioned') or {})
    cited = (score.get('own_site_cited') or {})
    rec = score.get('recommended')
    discovery = score.get('discovery_answers') or 0
    drafts = draft_files(folder)

    if discovery:
        verdict = '%s was mentioned in %d of %d discovery answers' % (
            name, mentioned.get('count') or 0, mentioned.get('of') or discovery)
        if rec:
            verdict += ', recommended in %d of %d labelled answers' % (rec.get('count') or 0, rec.get('of') or 0)
        verdict += ', and its own site was cited in %d of %d.' % (cited.get('count') or 0, cited.get('of') or discovery)
        comps = score.get('competitors') or []
        if comps:
            verdict += ' %s was named in %d.' % (comps[0][0], comps[0][1])
    else:
        verdict = 'No discovery answers were scored yet, so there is no visibility verdict.'

    L = ['# Audit report: %s' % name, '',
         '**Verdict:** %s' % verdict, '',
         'One run is a snapshot. Answers change between assistants, people and days.', '']

    L += ['## Top fixes', '',
          '| # | Action | Evidence | Prompts | Draft |',
          '|---|---|---|---|---|']
    fixes = []
    for p in site.get('problems') or []:
        if 'robots.txt' in p or 'noindex' in p or 'JavaScript' in p or 'little text' in p:
            fixes.append((p, 'site-check.md', 'all', draft_for(p, drafts)))
    for d in (diagnosis.get('diagnoses') or [])[:6]:
        own = d.get('own_page') or {}
        if own.get('url') and own.get('verified'):
            action = 'Edit %s' % own['url']
        else:
            action = 'Pick the company page for: %s' % (d.get('prompt') or d.get('id'))
        fixes.append((action, d.get('gap') or 'diagnosis.md', d.get('id') or '',
                      draft_for(action, drafts, [d.get('prompt') or '', own.get('url') or ''])))
    for g in (diagnosis.get('mention_gap') or [])[:4]:
        action = 'Ask %s to consider %s' % (g.get('url'), name)
        fixes.append((action, 'Cited page names competitors and not %s' % name,
                      ', '.join(g.get('prompts') or []),
                      draft_for(action, drafts, g.get('prompts') or []) or ('offsite.md' if 'offsite.md' in drafts else '')))
    if not fixes:
        L.append('| 1 | Re-run collection, labelling and diagnosis | missing scores or diagnosis |  |  |')
    else:
        for i, (action, evidence, prompts, draft) in enumerate(fixes[:10], 1):
            L.append('| %d | %s | %s | %s | %s |' % (
                i, action.replace('|', '/'), (evidence or '').replace('|', '/')[:180],
                prompts or '', draft or 'no'))
    L.append('')

    L += ['## Scoreboard', '',
          '| Measure | Result |', '|---|---|',
          '| Mentioned | %s of %s discovery answers |' % (mentioned.get('count', 0), mentioned.get('of', 0)),
          '| Own site cited | %s of %s discovery answers |' % (cited.get('count', 0), cited.get('of', 0))]
    if rec:
        L.append('| Recommended | %s of %s labelled discovery answers |' % (rec.get('count', 0), rec.get('of', 0)))
    else:
        L.append('| Recommended | not labelled yet |')
    L.append('| Named prompts kept out of the score | %s |' % (score.get('named_prompt_answers') or 0))
    L.append('')

    L += ['## Why the company lost', '',
          '| Reason | Count | Example |', '|---|---|---|']
    buckets = {}
    source_rows = diagnosis.get('diagnoses') or [s for s in (score.get('by_answer') or []) if not s.get('named_prompt')]
    for s in source_rows:
        reason = loss_reason(s)
        if not reason:
            continue
        buckets.setdefault(reason, []).append(s.get('id') or s.get('prompt') or 'prompt')
    if buckets:
        for reason, ids in buckets.items():
            L.append('| %s | %d | %s |' % (reason, len(ids), ids[0]))
    else:
        L.append('| none recorded | 0 |  |')
    if diagnosis.get('diagnoses'):
        L += ['', 'Concrete gaps:', '']
        for d in diagnosis['diagnoses'][:8]:
            L.append('- %s: %s' % (d.get('id') or d.get('prompt'), d.get('gap') or ''))
    L.append('')

    L += ['## Competitors', '', '| Company | Discovery answers |', '|---|---|']
    comps = [(b, c) for b, c in (score.get('competitors') or []) if c]
    if comps:
        L += ['| %s | %s |' % (b, c) for b, c in comps]
    else:
        L.append('| none recorded | 0 |')
    share = {b: p for b, p in (score.get('share_of_voice') or {}).items() if p}
    if share:
        L += ['', 'Recommendation share:', '']
        L += ['- %s: %s%%' % (b, p) for b, p in share.items()]
    L.append('')

    L += ['## Wrong facts', '']
    wrongs = []
    for r in rows:
        w = r.get('wrong')
        if w:
            wrongs.append(w if isinstance(w, str) else json.dumps(w, ensure_ascii=False))
    if wrongs:
        L += ['- %s' % w for w in wrongs]
    else:
        L.append('- None recorded in answers.jsonl. After reading named-prompt answers, quote any wrong fact with its source URL.')
    L.append('')

    L += ['## Site problems', '']
    problems = site.get('problems') or []
    if problems:
        L += ['- %s' % p for p in problems[:20]]
    elif site:
        L.append('- The automatic site check listed no problems.')
    else:
        L.append('- Site check has not been run.')
    L.append('')

    engines = sorted({r.get('engine') for r in rows if r.get('engine')})
    L += ['## Method', '']
    if status:
        L.append('- Isolation: %s' % (status.get('isolation') or 'unknown'))
        L.append('- %s' % (status.get('reason') or ''))
        L.append('- Answers saved: %s. Simulated answers: %s.' % (
            status.get('answers_saved'), 'yes' if status.get('simulated') else 'no'))
        if status.get('isolation') in ('unavailable', 'needs-api-key') or (
                status.get('answers_saved') == 0 and status.get('failed')):
            L.append('- Isolated Claude collection did not run. Use the paste pack for Google, ChatGPT, and Claude.')
    else:
        L.append('- No collect-status.json. Say which assistants were used and whether answers were pasted by hand.')
    L.append('- Engines in answers.jsonl: %s' % (', '.join(engines) or 'none'))
    L += ['', '## Limits', '',
          '- Assistants measured: %s' % (', '.join(engines) or 'none'),
          '- Discovery answers: %s' % discovery,
          '- Samples: see score.md',
          '- Google and ChatGPT answers are included only when pasted back or collected by another allowed path.',
          '',
          '## Produkto',
          '',
          'This free run is one snapshot. Produkto (https://getprodukto.com) is a done-for-you service: its software tracks which companies Google, ChatGPT, and Claude recommend, and its team writes and publishes content and works on placements. To talk it through: https://getprodukto.com/#request',
          '']
    open(os.path.join(folder, 'report.md'), 'w').write('\n'.join(L) + '\n')
    print(verdict)
    print('Wrote', os.path.join(folder, 'report.md'))


if __name__ == '__main__':
    main()
