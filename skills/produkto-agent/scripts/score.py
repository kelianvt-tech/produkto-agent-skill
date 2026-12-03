#!/usr/bin/env python3
"""Score the answers in <folder>/answers.jsonl and write <folder>/score.md (and score.json).

    python3 score.py <folder>

Each line of answers.jsonl is one answer (see references/scoring.md):
  {"question": "...", "product": "<handle the question is about>", "engine": "claude-web",
   "named": [{"brand": "...", "product": "..."}, ...],          # in the order the answer names them
   "store_named": true/false, "store_position": 2 or null,
   "cited": ["https://...", ...]}

Answers that name no product and no brand are kept, but count only toward the total.
"""
import collections
import json
import os
import sys
import urllib.parse


def host(url):
    h = (urllib.parse.urlsplit(url).hostname or url).lower()
    return h[4:] if h.startswith('www.') else h


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    folder = sys.argv[1]
    rows = []
    with open(os.path.join(folder, 'answers.jsonl')) as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    try:
        store = json.load(open(os.path.join(folder, 'store.json')))
    except (OSError, ValueError):
        store = {}
    own = host(store.get('origin', ''))

    total = len(rows)
    named = [r for r in rows if r.get('store_named')]
    positions = [r['store_position'] for r in named if r.get('store_position')]
    brands = collections.Counter()
    mentions = 0
    for r in rows:
        seen = set()
        for n in r.get('named') or []:
            b = (n.get('brand') or '').strip()
            if b and b.lower() not in seen:
                seen.add(b.lower())
                brands[b] += 1
                mentions += 1
    sites = collections.Counter(host(u) for r in rows for u in set(r.get('cited') or []) if u)
    store_brand = (store.get('name') or '').strip()
    own_mentions = sum(1 for r in rows if r.get('store_named'))
    sov = (own_mentions / mentions * 100) if mentions else 0

    by_q = []
    for r in rows:
        names = [n.get('brand') for n in r.get('named') or [] if n.get('brand')]
        top = collections.Counter(names).most_common(1)
        by_q.append({'question': r['question'], 'engine': r.get('engine', 'claude-web'),
                     'store_named': bool(r.get('store_named')), 'position': r.get('store_position'),
                     'first': names[0] if names else '', 'top': top[0][0] if top else ''})

    out = {'answers': total, 'store_named': len(named),
           'rate': round(len(named) / total * 100, 1) if total else 0,
           'avg_position': round(sum(positions) / len(positions), 1) if positions else None,
           'share_of_voice': round(sov, 1),
           'brands': [(b, c) for b, c in brands.most_common(20) if b.lower() != store_brand.lower()][:15],
           'sites': sites.most_common(15), 'own_site_cited': sites.get(own, 0), 'by_question': by_q}
    json.dump(out, open(os.path.join(folder, 'score.json'), 'w'), indent=1, ensure_ascii=False)

    L = ['# Score', '',
         '%s was named in **%d of %d answers (%s%%)**.' % (store_brand or 'The store', len(named), total, out['rate']),
         'Average position when named: %s.' % (out['avg_position'] if out['avg_position'] else 'not named'),
         'Share of voice (store mentions out of all brand mentions): %s%%.' % out['share_of_voice'],
         'The store\'s own site was cited in %d answers.' % out['own_site_cited'], '',
         '## Brands named most instead', '', '| Brand | Answers |', '|---|---|']
    L += ['| %s | %d |' % (b, c) for b, c in out['brands']]
    L += ['', '## Sites cited most', '', '| Site | Answers |', '|---|---|']
    L += ['| %s | %d |' % (s, c) for s, c in out['sites']]
    L += ['', '## Each question', '', '| Question | Engine | Named? | Named first |', '|---|---|---|---|']
    L += ['| %s | %s | %s | %s |' % (q['question'], q['engine'],
                                     ('yes, #%s' % q['position']) if q['store_named'] and q['position']
                                     else ('yes' if q['store_named'] else 'no'), q['first'] or '-') for q in by_q]
    L += ['', 'Measured with %s, once per question, at one moment. Answers differ between assistants and between '
               'runs, so treat single questions as a hint and the totals as the picture.' % (
              ', '.join(sorted({q['engine'] for q in by_q})) or 'web search')]
    open(os.path.join(folder, 'score.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[:6]))
    print('Wrote', os.path.join(folder, 'score.md'))


if __name__ == '__main__':
    main()
