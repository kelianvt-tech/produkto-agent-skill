#!/usr/bin/env python3
"""Write report.md from the measured files in a run folder.

    python3 report.py <folder>

Uses company.json, score.json, site-check.json, answers.jsonl and collect-status.json.
Does not invent scores or answers. Missing pieces are named as missing.
"""
import json
import os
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

    if discovery:
        verdict = '%s was mentioned in %d of %d discovery answers' % (
            name, mentioned.get('count') or 0, mentioned.get('of') or discovery)
        if rec:
            verdict += ', recommended in %d of %d labelled answers' % (rec.get('count') or 0, rec.get('of') or 0)
        verdict += ', and its own site was cited in %d of %d.' % (cited.get('count') or 0, cited.get('of') or discovery)
    else:
        verdict = 'No discovery answers were scored yet, so there is no visibility verdict.'

    L = ['# Audit report: %s' % name, '',
         '## Verdict', '', verdict, '',
         'One run is a snapshot. Answers change between assistants, people and days.', '']

    L += ['## How answers were collected', '']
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
    engines = sorted({r.get('engine') for r in rows if r.get('engine')})
    L.append('- Engines in answers.jsonl: %s' % (', '.join(engines) or 'none'))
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

    L += ['## Competitors', '', '| Company | Discovery answers |', '|---|---|']
    comps = score.get('competitors') or []
    if comps:
        L += ['| %s | %s |' % (b, c) for b, c in comps]
    else:
        L.append('| none recorded | 0 |')
    if score.get('share_of_voice'):
        L += ['', 'Recommendation share:', '']
        L += ['- %s: %s%%' % (b, p) for b, p in score['share_of_voice'].items()]
    L.append('')

    L += ['## Why the company loses', '']
    losses = []
    diagnoses = diagnosis.get('diagnoses') or []
    if diagnoses:
        for d in diagnoses[:12]:
            L.append('- %s' % (d.get('prompt') or d.get('id') or 'prompt'))
            L.append('  %s' % (d.get('gap') or 'No gap written.'))
            losses.append(d.get('prompt') or d.get('id') or 'prompt')
        gaps = diagnosis.get('mention_gap') or []
        if gaps:
            L += ['', 'Pages that name competitors and not the company:', '']
            for g in gaps[:8]:
                L.append('- %s (%s): names %s' % (
                    g.get('url'), g.get('kind'), ', '.join(g.get('competitors_named') or [])))
    else:
        for s in score.get('by_answer') or []:
            if s.get('named_prompt'):
                continue
            if s.get('recommended') is False:
                if s.get('own_site_cited') and not s.get('mentioned'):
                    losses.append('Cited, not named: %s' % (s.get('prompt') or s.get('id')))
                elif s.get('mentioned'):
                    losses.append('Named, not recommended: %s' % (s.get('prompt') or s.get('id')))
                else:
                    losses.append('Not in the answer: %s' % (s.get('prompt') or s.get('id')))
            elif s.get('recommended') is None and not s.get('mentioned'):
                losses.append('Not mentioned: %s' % (s.get('prompt') or s.get('id')))
        if losses:
            L += ['- %s' % x for x in losses[:20]]
            L.append('- Run diagnose.py for the concrete gap behind each lost prompt.')
        else:
            L.append('- No lost discovery prompts recorded, or recommendation labels are still missing.')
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

    L += ['## Ranked fixes', '',
          'Each fix below is tied to a measured finding. Drafts, when written, live in `fixes/`.', '']
    fixes = []
    for p in problems:
        if 'robots.txt' in p or 'noindex' in p or 'JavaScript' in p or 'little text' in p:
            fixes.append(p)
    for s in score.get('sites') or []:
        host, n = s[0], s[1]
        own = (company.get('origin') or '').replace('https://', '').replace('http://', '').replace('www.', '')
        if host and host != own and n:
            fixes.append('Review %s, cited in %d discovery answers, and whether it names %s.' % (host, n, name))
    for item in losses[:5]:
        fixes.append('Work the prompt that lost: %s' % item)
    if not fixes:
        L.append('1. Re-run collection and labelling before ranking fixes.')
    else:
        for i, f in enumerate(fixes[:12], 1):
            L.append('%d. %s' % (i, f))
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
