#!/usr/bin/env python3
"""Check whether Google, ChatGPT, and Claude can reach and read a site.

    python3 site_check.py <site-url> <folder>

Reads robots.txt, llms.txt, the sitemap (full URL count, even when large), and a
bounded set of key pages: homepage, pricing, features, compare, guides or docs.
For each page: status, canonical, noindex, text without JavaScript, structured
data types, and whether prices appear in the HTML. Also fetches the homepage
with a few crawler user-agent strings. That fetch is not a real crawler: CDNs
often decide by IP address, so a mismatch is a hint to check bot settings, not
proof of a block. Standard library only.
"""
import html
import json
import os
import re
import sys
import time
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from company import get, get_with_headers, get_patient, origin_of, sitemap_inventory, load_company, kind_of, UA  # noqa: E402

BOTS = (
    ('OAI-SearchBot', 'ChatGPT search', 'answers'),
    ('ChatGPT-User', 'ChatGPT opening a page for a user', 'answers'),
    ('Claude-SearchBot', 'Claude search', 'answers'),
    ('Claude-User', 'Claude opening a page for a user', 'answers'),
    ('Googlebot', 'Google Search, including AI Overviews and AI Mode', 'search'),
    ('Bingbot', 'Bing, which some assistants use as an index', 'search'),
    ('Google-Extended', 'Gemini apps (not Google Search ranking)', 'optional'),
    ('GPTBot', 'OpenAI model training', 'training'),
    ('ClaudeBot', 'Anthropic model training', 'training'),
    ('CCBot', 'Common Crawl (training)', 'training'),
)

CRAWLER_UAS = {
    'OAI-SearchBot': 'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; OAI-SearchBot/1.0; +https://openai.com/searchbot',
    'ChatGPT-User': 'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; ChatGPT-User/1.0; +https://openai.com/bot',
    'Claude-SearchBot': 'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; Claude-SearchBot/1.0; +https://www.anthropic.com',
    'Claude-User': 'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; Claude-User/1.0; +Claude-User@anthropic.com',
    'Googlebot': 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)',
}

UA_CAVEAT = (
    'This test sends each crawler name from this machine. Real crawlers are often recognised by '
    'network address, so a firewall may treat this request differently from the real crawler. '
    'A mismatch is a reason to check bot settings or logs, not proof of a block.'
)

PRICE_RE = re.compile(r'(?:[$€£]\s?\d[\d,.]*(?:\s?/\s?(?:mo|month|yr|year|user|seat))?|\d[\d,.]*\s?(?:USD|EUR|GBP))', re.I)
CHALLENGE_RE = re.compile(r'just a moment|attention required|verify you are human|captcha|cf-browser-verification', re.I)
KEY_KINDS = ('pricing', 'features', 'compare', 'docs', 'article', 'product', 'service', 'about')
CRAWL_CAP = 12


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


def jsonld_types(body):
    types = set()
    for raw in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', body or '', re.S | re.I):
        try:
            data = json.loads(html.unescape(raw.strip()))
        except ValueError:
            types.add('(broken JSON-LD)')
            continue
        stack = data if isinstance(data, list) else [data]
        while stack:
            d = stack.pop()
            if isinstance(d, list):
                stack += d
            elif isinstance(d, dict):
                t = d.get('@type')
                if isinstance(t, list):
                    types.update(str(x) for x in t)
                elif t:
                    types.add(str(t))
                if '@graph' in d:
                    stack += d['@graph'] if isinstance(d['@graph'], list) else [d['@graph']]
    return sorted(types)


def canonical_of(body, base):
    m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\']([^"\']+)', body or '', re.I) or \
        re.search(r'<link[^>]+href=["\']([^"\']+)["\'][^>]*rel=["\']canonical["\']', body or '', re.I)
    if not m:
        return None
    return urllib.parse.urljoin(base, html.unescape(m.group(1).strip()))


def robots_meta(body):
    metas = ' '.join(re.findall(r'<meta[^>]+name=["\']?(?:robots|googlebot)["\']?[^>]*>', body or '', re.I)).lower()
    return metas


def norm_url(url):
    parts = urllib.parse.urlsplit(url or '')
    host = (parts.hostname or '').lower()
    if host.startswith('www.'):
        host = host[4:]
    path = (parts.path or '/').rstrip('/') or '/'
    return host + path.lower()


def inspect_page(url):
    s, final, body, headers = get_with_headers(url)
    if s == 429:
        time.sleep(2)
        s, final, body, headers = get_with_headers(url)
    headers = {k.lower(): v for k, v in (headers or {}).items()}
    text = page_text(body) if s == 200 else ''
    robots = robots_meta(body)
    xrobots = (headers.get('x-robots-tag') or '').lower()
    canonical = canonical_of(body, final or url) if s == 200 else None
    prices = PRICE_RE.findall(text)[:12]
    return {
        'url': url,
        'final_url': final,
        'status': s,
        'kind': kind_of(url),
        'words_in_html': len(text.split()),
        'canonical': canonical,
        'canonical_matches': (norm_url(canonical) == norm_url(final or url)) if canonical else False,
        'noindex': 'noindex' in robots or 'noindex' in xrobots,
        'structured_data': jsonld_types(body) if s == 200 else [],
        'prices_in_html': prices,
        'pricing_visible': bool(prices),
    }


def pick_crawl_urls(origin, inv, profile, cap=CRAWL_CAP):
    urls = [origin.rstrip('/') + '/']
    seen = {norm_url(urls[0])}
    pool = list(inv.get('urls') or [])
    for page in profile.get('pages') or []:
        if page.get('url'):
            pool.append(page['url'])
    by_kind = {}
    for u in pool:
        by_kind.setdefault(kind_of(u), []).append(u)
    for kind in KEY_KINDS:
        for u in by_kind.get(kind, [])[:2]:
            n = norm_url(u)
            if n not in seen:
                urls.append(u)
                seen.add(n)
            if len(urls) >= cap:
                return urls
    product_added = sum(1 for u in urls if kind_of(u) == 'product')
    if profile.get('mode') == 'store':
        for handle in (profile.get('focus') or [])[:2]:
            u = origin.rstrip('/') + '/products/' + handle
            if norm_url(u) not in seen:
                urls.append(u)
                seen.add(norm_url(u))
                product_added += 1
        for u in by_kind.get('product', []):
            if product_added >= 2 or len(urls) >= cap:
                break
            if norm_url(u) not in seen:
                urls.append(u)
                seen.add(norm_url(u))
                product_added += 1
    for u in pool:
        if len(urls) >= cap:
            break
        kind = kind_of(u)
        if norm_url(u) in seen or kind in ('policy',):
            continue
        if kind == 'product' and product_added >= 2:
            continue
        urls.append(u)
        seen.add(norm_url(u))
        if kind == 'product':
            product_added += 1
    return urls[:cap]


def looks_challenged(status, headers, body):
    headers = {k.lower(): v for k, v in (headers or {}).items()}
    if status in (403, 429, 503):
        return True
    if 'cf-mitigated' in headers:
        return True
    return bool(CHALLENGE_RE.search((body or '')[:5000]))


def sitemap_report(inv):
    note = ''
    if not inv.get('count_complete', True):
        note = ('Sitemap file cap reached after %d files. Counted %d URLs so far; more sitemap files were left unread. '
                'The count is incomplete, not a silent trim of a finished total.' % (
                    inv.get('files_read') or 0, inv.get('url_count') or 0))
    elif (inv.get('url_count') or 0) > len(inv.get('urls') or []):
        note = ('Counted %d URLs. Kept %d addresses for page picking; the count itself is the full total.' % (
            inv['url_count'], len(inv.get('urls') or [])))
    return {
        'url_count': inv.get('url_count') or 0,
        'count_complete': bool(inv.get('count_complete', True)),
        'files_read': inv.get('files_read') or 0,
        'urls_with_lastmod': inv.get('urls_with_lastmod') or 0,
        'newest_lastmod': inv.get('newest_lastmod'),
        'distinct_lastmod_dates': inv.get('distinct_lastmod_dates') or 0,
        'note': note,
        'sitemaps': inv.get('sitemaps') or [],
    }


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    origin, folder = origin_of(sys.argv[1]), sys.argv[2]
    os.makedirs(folder, exist_ok=True)
    profile = load_company(folder)
    origin = profile.get('origin') or origin
    store_mode = profile.get('mode') == 'store'
    res = {'origin': origin, 'mode': profile.get('mode') or 'company'}

    s, _, robots = get(origin + '/robots.txt')
    robots = robots if s == 200 else ''
    groups = robots_groups(robots)
    paths = ['/', '/pricing', '/docs', '/features']
    if store_mode:
        paths += ['/products/x', '/collections/all']
    res['crawlers'] = [{'bot': b, 'for': w, 'kind': k,
                        'blocked_on': [p for p in paths if not allowed(groups, b, p)]} for b, w, k in BOTS]
    res['robots_found'] = bool(robots)

    home = inspect_page(origin + '/')
    res['home_status'] = home['status']
    res['home_words_in_html'] = home['words_in_html']
    res['home_noindex'] = home['noindex']
    res['home_canonical'] = home['canonical']
    res['home_structured_data'] = home['structured_data']

    inv = sitemap_inventory(origin)
    res['sitemap'] = sitemap_report(inv)

    s3, _, llms = get(origin + '/llms.txt')
    res['llms_txt'] = s3 == 200 and not (llms or '').lstrip().lower().startswith(('<!doctype', '<html'))

    crawl_urls = pick_crawl_urls(origin, inv, profile)
    pages = []
    for i, u in enumerate(crawl_urls):
        pages.append(inspect_page(u))
        if i:
            time.sleep(0.25)
    res['pages'] = pages

    pricing_pages = [p for p in pages if p['kind'] == 'pricing' or '/pricing' in (p['url'] or '')]
    if not pricing_pages:
        guess = inspect_page(origin.rstrip('/') + '/pricing')
        pricing_pages = [guess]
        if guess['status'] == 200:
            pages.append(guess)
            res['pages'] = pages
    res['pricing'] = [{
        'url': p['url'], 'status': p['status'], 'pricing_visible': p['pricing_visible'],
        'prices_in_html': p['prices_in_html'], 'words_in_html': p['words_in_html'],
    } for p in pricing_pages]

    browser_ok = home['status'] == 200
    fetches = {}
    for name, ua in CRAWLER_UAS.items():
        st, final, body, headers = get_with_headers(origin + '/', ua=ua)
        fetches[name] = {
            'status': st,
            'challenged': looks_challenged(st, headers, body),
            'words_in_html': len(page_text(body).split()) if st == 200 else 0,
        }
        time.sleep(0.2)
    res['crawler_user_agent_fetch'] = fetches
    res['crawler_user_agent_caveat'] = UA_CAVEAT
    res['honest_user_agent'] = UA

    problems = []
    if not robots:
        pass
    for c in res['crawlers']:
        if c['kind'] in ('answers', 'search') and c['blocked_on']:
            problems.append('%s is blocked on %s in robots.txt.' % (c['bot'], ', '.join(c['blocked_on'])))
    if home['noindex']:
        problems.append('The homepage asks not to be indexed.')
    if home['status'] == 200 and home['words_in_html'] < 80:
        problems.append('The homepage HTML has little text without JavaScript (%d words).' % home['words_in_html'])
    if home['status'] == 200 and not home['canonical']:
        problems.append('The homepage has no canonical tag.')
    for p in pages:
        if p['status'] != 200:
            if p['status'] == 429:
                problems.append('%s returned HTTP 429 (rate limited). This is not proof the page is missing.' % p['url'])
            else:
                problems.append('%s returned HTTP %s.' % (p['url'], p['status']))
            continue
        if p['noindex']:
            problems.append('%s has a noindex tag.' % p['url'])
        if not p['canonical']:
            problems.append('%s has no canonical tag.' % p['url'])
        elif not p['canonical_matches']:
            problems.append('%s canonical points to %s.' % (p['url'], p['canonical']))
        if p['words_in_html'] < 40:
            problems.append('%s has almost no text in the HTML without JavaScript.' % p['url'])
    for p in pricing_pages:
        if p['status'] == 200 and not p['pricing_visible']:
            problems.append('No price found in the HTML of %s. If the page shows prices, they may be in images or scripts.' % p['url'])
        elif p['status'] not in (200, 0) and p['status'] != 404:
            problems.append('Pricing page %s returned HTTP %s.' % (p['url'], p['status']))
    sm = res['sitemap']
    if sm['url_count'] == 0:
        problems.append('No sitemap URLs found.')
    elif sm['urls_with_lastmod'] == 0:
        problems.append('Sitemap URLs have no last-modified dates.')
    elif sm['distinct_lastmod_dates'] == 1 and sm['url_count'] > 20:
        problems.append('Every counted sitemap URL has the same last-modified date.')
    if sm['note']:
        problems.append(sm['note'])
    for name, row in fetches.items():
        if browser_ok and row['challenged']:
            problems.append('Homepage loads for the honest script name, but a request labelled %s got HTTP %s or a challenge page. %s' % (
                name, row['status'], UA_CAVEAT))
    res['problems'] = problems

    json.dump(res, open(os.path.join(folder, 'site-check.json'), 'w'), indent=1)

    L = ['# Site check: %s' % origin, '']
    if not robots:
        L.append('- No robots.txt found, so no crawler is blocked by it.')
    for kind, label in (('answers', 'Crawlers behind ChatGPT and Claude'),
                        ('search', 'Search crawlers behind Google and Bing'),
                        ('optional', 'Gemini apps'),
                        ('training', 'Model-training crawlers (blocking these is a choice)')):
        rows = [c for c in res['crawlers'] if c['kind'] == kind]
        bad = [c for c in rows if c['blocked_on']]
        L.append('- **%s:** %s' % (label, 'all let in' if not bad else 'BLOCKED: ' + ', '.join(
            '%s on %s' % (c['bot'], ', '.join(c['blocked_on'])) for c in bad)))
    L += [
        '- **Homepage noindex:** %s' % ('YES, the homepage asks not to be indexed' if res['home_noindex'] else 'no'),
        '- **Homepage canonical:** %s' % (res['home_canonical'] or 'none found'),
        '- **Text in the HTML:** about %d words on the homepage arrive without JavaScript%s.' % (
            res['home_words_in_html'],
            ' (low: most AI crawlers do not run JavaScript)' if res['home_words_in_html'] < 80 else ''),
        '- **Homepage structured data:** %s' % (', '.join(res['home_structured_data']) or 'none found'),
        '- **Sitemap:** %d URLs counted%s. Newest last-modified: %s.' % (
            sm['url_count'],
            '' if sm['count_complete'] else ' (incomplete: sitemap file cap reached)',
            sm['newest_lastmod'] or 'none'),
        '- **llms.txt:** %s' % ('found' if res['llms_txt'] else 'none'),
        '- **Crawler user-agent fetch:** %s' % UA_CAVEAT,
        '',
        '## Key pages',
        '',
        '| Page | Status | Canonical | Noindex | Words in HTML | Structured data | Prices in HTML |',
        '|---|---|---|---|---|---|---|',
    ]
    for p in pages:
        L.append('| %s | %s | %s | %s | %d | %s | %s |' % (
            p['url'], p['status'],
            'yes' if p['canonical_matches'] else (p['canonical'] or 'none'),
            'yes' if p['noindex'] else 'no',
            p['words_in_html'],
            ', '.join(p['structured_data']) or 'none',
            'yes' if p['pricing_visible'] else 'no'))
    if problems:
        L += ['', '## Problems', '']
        L += ['- %s' % p for p in problems]
    open(os.path.join(folder, 'site-check.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[:12]))
    print('Wrote', os.path.join(folder, 'site-check.md'))


if __name__ == '__main__':
    main()
