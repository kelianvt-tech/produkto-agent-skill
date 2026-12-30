#!/usr/bin/env python3
"""Fetch cited pages and shortlisted company pages, and save readable extracts.

    python3 pages.py <folder> [--limit 20]

Reads answers.jsonl first. If diagnosis.json exists, also fetches the sitemap
shortlist. Writes pages/*.md with the page title and enough body text to check
names, prices and claims. Run this after diagnose.py. Standard library only.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diagnose import read_page_full  # noqa: E402
from score import load_rows  # noqa: E402


def slug(url):
    return re.sub(r'[^a-z0-9]+', '-', (url or '').lower()).strip('-')[:80] or 'page'


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    folder = sys.argv[1]
    limit = 20
    if '--limit' in sys.argv:
        limit = int(sys.argv[sys.argv.index('--limit') + 1])
    urls = []
    if os.path.exists(os.path.join(folder, 'answers.jsonl')):
        for row in load_rows(folder):
            for u in row.get('cited') or []:
                if u not in urls:
                    urls.append(u)
    try:
        diagnosis = json.load(open(os.path.join(folder, 'diagnosis.json')))
        for d in diagnosis.get('diagnoses') or []:
            for item in d.get('page_shortlist') or []:
                own = item.get('url')
                if own and own not in urls:
                    urls.append(own)
            own = (d.get('own_page') or {}).get('url')
            if own and own not in urls:
                urls.append(own)
    except (OSError, ValueError):
        pass
    out_dir = os.path.join(folder, 'pages')
    os.makedirs(out_dir, exist_ok=True)
    read = 0
    for url in urls[:limit]:
        page = read_page_full(url)
        path = os.path.join(out_dir, slug(url) + '.md')
        with open(path, 'w', encoding='utf-8') as f:
            if page.get('read'):
                f.write('# %s\n\n%s\n\n%s\n' % (page.get('title') or url, url, page.get('text') or ''))
                read += 1
            else:
                f.write('# Unread\n\n%s\n\n%s\n' % (url, page.get('note') or 'Could not read this page.'))
    print('Saved %d of %d page extracts in %s' % (read, min(len(urls), limit), out_dir))


if __name__ == '__main__':
    main()
