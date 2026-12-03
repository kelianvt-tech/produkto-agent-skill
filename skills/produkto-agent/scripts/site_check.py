#!/usr/bin/env python3
"""Check whether AI assistants can read a store, and write <folder>/site-check.md (and site-check.json).

    python3 site_check.py <store-url> <folder>

Reads robots.txt, the homepage, the sitemap, /llms.txt and the focus product pages from <folder>/store.json.
It never pretends to be a crawler: bot protection that recognises real crawlers by network address can't be
tested from outside, so that is listed as something to check by hand. Standard library only.
"""
import html
import json
import os
import re
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from store import get, origin_of  # noqa: E402

# (robots.txt token, what it is for, kind). From each company's crawler documentation.
BOTS = (('OAI-SearchBot', 'ChatGPT search and shopping', 'answers'),
        ('ChatGPT-User', 'ChatGPT opening a page for a user', 'answers'),
        ('PerplexityBot', 'Perplexity answers', 'answers'),
        ('Perplexity-User', 'Perplexity opening a page for a user', 'answers'),
        ('Claude-SearchBot', 'Claude search', 'answers'),
        ('Claude-User', 'Claude opening a page for a user', 'answers'),
        ('Googlebot', 'Google Search, AI Overviews, AI Mode', 'search'),
        ('Bingbot', 'Bing and Microsoft Copilot', 'search'),
        ('Google-Extended', 'Gemini apps (not Google Search)', 'optional'),
        ('GPTBot', 'OpenAI model training', 'training'),
        ('ClaudeBot', 'Anthropic model training', 'training'),
        ('CCBot', 'Common Crawl (training)', 'training'))


def robots_groups(text):
    groups, agents, rules, last = [], set(), [], None
    for line in text.splitlines():
        line = line.split('#', 1)[0].strip()
        if ':' not in line:
            continue
        field, value = (s.strip() for s in line.split(':', 1))
        field = field.lower()
        if field == 'user-agent':
            if last == 'rule':
                groups.append((agents, rules))
                agents, rules = set(), []
            agents.add(value.lower())
            last = 'agent'
        elif field in ('allow', 'disallow') and agents:
            if value or field == 'allow':
                rules.append((field == 'allow', value))
            last = 'rule'
    if agents:
        groups.append((agents, rules))
    return groups


def allowed(groups, bot, path):
    """Longest matching rule wins, Allow wins a tie; a bot with no group of its own follows '*'."""
    bot = bot.lower()
    has_own = any(bot in a for a, _ in groups)
    rules = [r for a, rs in groups if (bot in a if has_own else '*' in a) for r in rs]
    best = None
    for allow, p in rules:
        rx = ''.join('.*' if c == '*' else re.escape(c) for c in p.rstrip('$')) + ('$' if p.endswith('$') else '')
        if p and re.match(rx, path):
            key = (len(p), allow)
            best = key if best is None or key > best else best
    return best is None or best[1]


def page_text(body):
    t = re.sub(r'<(script|style|noscript)[^>]*>.*?</\1>', ' ', body or '', flags=re.S | re.I)
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t))).strip()


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    origin, folder = origin_of(sys.argv[1]), sys.argv[2]
    try:
        store = json.load(open(os.path.join(folder, 'store.json')))
        origin = store.get('origin') or origin
    except (OSError, ValueError):
        store = {}
    res = {'origin': origin}

    s, _, robots = get(origin + '/robots.txt')
    robots = robots if s == 200 else ''
    groups = robots_groups(robots)
    paths = ['/', '/products/x', '/collections/all', '/blogs/news/x']
    res['crawlers'] = [{'bot': b, 'for': w, 'kind': k,
                        'blocked_on': [p for p in paths if not allowed(groups, b, p)]} for b, w, k in BOTS]
    res['robots_found'] = bool(robots)

    s, _, home = get(origin + '/')
    res['home_status'] = s
    res['home_words_in_html'] = len(page_text(home).split())
    metas = ' '.join(re.findall(r'<meta[^>]+name=["\']?robots["\']?[^>]*>', home or '', re.I)).lower()
    res['home_noindex'] = 'noindex' in metas

    sm = re.findall(r'(?im)^\s*sitemap:\s*(\S+)', robots)
    s2, _, _ = get(origin + '/sitemap.xml') if not sm else (200, '', '')
    res['sitemap'] = sm[0] if sm else (origin + '/sitemap.xml' if s2 == 200 else None)

    s3, _, llms = get(origin + '/llms.txt')
    res['llms_txt'] = s3 == 200 and not llms.lstrip().lower().startswith(('<!doctype', '<html'))

    json.dump(res, open(os.path.join(folder, 'site-check.json'), 'w'), indent=1)

    L = ['# Site check: %s' % origin, '']
    if not robots:
        L.append('- No robots.txt found, so no crawler is blocked by it.')
    for kind, label in (('answers', 'AI answer crawlers (ChatGPT, Perplexity, Claude)'),
                        ('search', 'Search crawlers behind Google AI Overviews / AI Mode and Copilot'),
                        ('optional', 'Gemini apps'), ('training', 'Model-training crawlers (blocking these is a choice)')):
        rows = [c for c in res['crawlers'] if c['kind'] == kind]
        bad = [c for c in rows if c['blocked_on']]
        L.append('- **%s:** %s' % (label, 'all let in' if not bad else 'BLOCKED: ' + ', '.join(
            '%s on %s' % (c['bot'], ', '.join(c['blocked_on'])) for c in bad)))
    L += ['- **Homepage noindex:** %s' % ('YES, the homepage asks not to be indexed' if res['home_noindex'] else 'no'),
          '- **Text in the HTML:** about %d words on the homepage arrive without JavaScript%s.' % (
              res['home_words_in_html'], ' (low: most AI crawlers don\'t run JavaScript)' if res['home_words_in_html'] < 80 else ''),
          '- **Sitemap:** %s' % (res['sitemap'] or 'none found'),
          '- **llms.txt:** %s' % ('found' if res['llms_txt'] else 'none (a draft is written in fixes/technical.md)'),
          '- **Bot protection:** can\'t be tested from outside. If the store uses its own Cloudflare account, check '
          'Security > Events for blocked AI crawlers.', '',
          'Product pages are checked by reading them with the web tool (stores rate-limit scripted reads); '
          'see references/technical.md.']
    open(os.path.join(folder, 'site-check.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[:10]))
    print('Wrote', os.path.join(folder, 'site-check.md'))


if __name__ == '__main__':
    main()
