#!/usr/bin/env python3
"""Explain why the company loses discovery prompts, from cited pages and the company's own pages.

    python3 diagnose.py <folder> [--fetch 12] [--prompts 8]

Reads company.json, answers.jsonl and score.json. For lost discovery prompts it
classifies cited pages, checks a bounded set of those pages for competitor and
company names, shortlists company pages from the crawled pages and the full
sitemap, and writes diagnosis.json plus diagnosis.md. The session picks the page.
Unverified shortlist rows are not a confirmed match. It does not invent a gap
when a page could not be read. Standard library only.
"""
import argparse
import json
import os
import re
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from company import get, kind_of, load_company, sitemap_inventory, text as html_text  # noqa: E402
from score import host, mentioned_in, names_of, competitor_map, load_rows, prompt_text, is_named_prompt  # noqa: E402

STOP = {
    'a', 'an', 'the', 'for', 'to', 'of', 'and', 'or', 'in', 'on', 'with', 'vs', 'best',
    'what', 'which', 'how', 'is', 'are', 'do', 'does', 'my', 'our', 'software', 'tool',
    'tools', 'platform', 'company', 'companies',
}
LIST_HINT = re.compile(r'best|top[- ]?\d|alternatives?|compare|versus|/vs[-/]|review', re.I)
THREAD_HOSTS = ('reddit.com', 'news.ycombinator.com', 'stackoverflow.com', 'stackexchange.com',
                'quora.com', 'indiehackers.com')
VIDEO_HOSTS = ('youtube.com', 'youtu.be', 'vimeo.com')
REVIEW_HOSTS = ('g2.com', 'capterra.com', 'trustradius.com', 'gartner.com', 'getapp.com',
                'softwareadvice.com', 'producthunt.com')
PAGE_TEXT = 40000
SHORTLIST = 8


def stem(tok):
    if tok.endswith('ies') and len(tok) > 5:
        return tok[:-3] + 'y'
    if tok.endswith('s') and not tok.endswith('ss') and len(tok) > 4:
        return tok[:-1]
    return tok


def tokens(text):
    raw = re.findall(r'[a-z0-9]+', (text or '').lower().replace('-', ' ').replace('/', ' '))
    return [stem(t) for t in raw if t not in STOP and len(t) > 2]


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


def page_pool(profile):
    pages = []
    seen = set()
    for p in profile.get('pages') or []:
        url = p.get('url')
        if url and url not in seen:
            pages.append(dict(p))
            seen.add(url)
    urls = list(profile.get('sitemap_urls') or [])
    if not urls and profile.get('origin'):
        try:
            urls = sitemap_inventory(profile['origin']).get('urls') or []
        except Exception:
            urls = []
    for u in urls:
        if u not in seen:
            pages.append({'url': u, 'title': '', 'h1': '', 'text': '', 'kind': kind_of(u)})
            seen.add(u)
    return pages


def score_page(prompt, page):
    want = set(tokens(prompt))
    if not want:
        return 0, 0, 0
    path = urllib.parse.urlsplit(page.get('url') or '').path
    url_hit = len(want & set(tokens(path)))
    title_hit = len(want & set(tokens('%s %s' % (page.get('title') or '', page.get('h1') or ''))))
    body_hit = len(want & set(tokens((page.get('text') or '')[:PAGE_TEXT])))
    return url_hit * 3 + title_hit * 2 + body_hit, url_hit, title_hit


def read_page_full(url):
    s, final, body = get(url)
    page = {'url': final if s == 200 else url, 'status': s, 'read': s == 200 and '<' in (body or '')}
    if page['read']:
        page['text'] = html_text(re.sub(r'(?is)<(nav|header|footer)[^>]*>.*?</\1>', ' ', body), PAGE_TEXT)
        page['title'] = ''
        page['h1'] = ''
        m = re.search(r'<title[^>]*>(.*?)</title>', body or '', re.S | re.I)
        if m:
            page['title'] = html_text(m.group(1), 200)
        h = re.search(r'<h1[^>]*>(.*?)</h1>', body or '', re.S | re.I)
        if h:
            page['h1'] = html_text(h.group(1), 200)
        page['kind'] = kind_of(page['url'])
    else:
        page['text'] = ''
        page['note'] = 'Could not read this page (HTTP %s).' % s
    return page


def shortlist_pages(prompt, pages, limit=SHORTLIST):
    ranked = []
    for p in pages or []:
        path = urllib.parse.urlsplit(p.get('url') or '').path
        url_hit = len(set(tokens(prompt)) & set(tokens(path)))
        title_hit = len(set(tokens(prompt)) & set(tokens('%s %s' % (p.get('title') or '', p.get('h1') or ''))))
        score = url_hit * 3 + title_hit * 2
        if score <= 0 and url_hit <= 0:
            continue
        ranked.append((score, url_hit, title_hit, p))
    ranked.sort(key=lambda x: (-x[0], -x[1], -x[2], x[3].get('url') or ''))
    out = []
    for score, url_hit, title_hit, p in ranked[:limit]:
        out.append({
            'url': p.get('url'),
            'title': p.get('title') or '',
            'kind': p.get('kind') or kind_of(p.get('url') or ''),
            'score': score,
            'url_hits': url_hit,
            'verified': False,
        })
    return out


def match_own_page(prompt, pages, fetch_missing=True):
    """Return a shortlist only. The session picks the page. Kept for older callers."""
    short = shortlist_pages(prompt, pages)
    if not short:
        return None
    return short[0]


def names_on(page_text, names):
    hit, _, _ = mentioned_in(page_text or '', names)
    return hit


def gap_for(prompt, own_page, cited_notes, company, shortlist=None):
    bits = []
    if own_page and own_page.get('verified'):
        bits.append('Existing page confirmed by the session: %s. Improve that page rather than writing a second one.' % own_page['url'])
    elif shortlist:
        bits.append('Shortlist only. Pick the company page from the sitemap shortlist after opening it. Do not treat an unverified URL as the page to edit.')
    else:
        bits.append('No company page was shortlisted for this prompt. Check the sitemap list before writing a new page.')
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
    extracts = os.path.join(folder, 'pages')
    os.makedirs(extracts, exist_ok=True)
    for item in fetch_list[:max(args.fetch, 0)]:
        page = read_page_full(item['url'])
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
            'excerpt': (page.get('text') or '')[:500],
        }
        if page.get('read'):
            slug = re.sub(r'[^a-z0-9]+', '-', item['url'].lower()).strip('-')[:80]
            with open(os.path.join(extracts, slug + '.md'), 'w', encoding='utf-8') as f:
                f.write('# %s\n\n%s\n\n%s\n' % (page.get('title') or item['url'], item['url'], page.get('text') or ''))

    diagnoses = []
    pages = page_pool(profile)
    for scored, row in lost:
        prompt = prompt_text(row) or (scored or {}).get('prompt') or ''
        shortlist = shortlist_pages(prompt, pages)
        own_page = None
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
            'page_shortlist': shortlist,
            'cited': notes,
            'gap': gap_for(prompt, own_page, notes, company or 'the company', shortlist),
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
        'sitemap_urls_considered': len(profile.get('sitemap_urls') or []),
    }
    json.dump(out, open(os.path.join(folder, 'diagnosis.json'), 'w'), indent=1, ensure_ascii=False)

    L = ['# Diagnosis: why the company loses', '',
         'Lost discovery prompts checked: %d. Cited pages read: %d. Unread: %d.' % (
             out['lost_prompts'], out['pages_read'], out['pages_unread']),
         'Scope is bounded: at most %d lost prompts and %d cited pages.' % (args.prompts, args.fetch),
         'The script shortlists company pages from the sitemap. Pick the page yourself after opening it.',
         'Search the full saved page text before claiming a name, price or fact is absent.',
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
        if d.get('page_shortlist'):
            L.append('Sitemap shortlist:')
            for item in d['page_shortlist']:
                L.append('- %s' % item['url'])
        L.append('')

    L += ['## Sitemap URLs', '',
          'Use this list, not only the shortlist, when picking a page for a lost prompt.', '']
    for u in (profile.get('sitemap_urls') or [])[:400]:
        L.append('- %s' % u)
    if len(profile.get('sitemap_urls') or []) > 400:
        L.append('- ... %d more URLs in company.json sitemap_urls' % (len(profile['sitemap_urls']) - 400))
    if not diagnoses:
        L.append('No lost discovery prompts were available to diagnose.')
    open(os.path.join(folder, 'diagnosis.md'), 'w').write('\n'.join(L) + '\n')
    print('Diagnosed %d lost prompts. Read %d cited pages.' % (out['lost_prompts'], out['pages_read']))
    print('Wrote', os.path.join(folder, 'diagnosis.md'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
