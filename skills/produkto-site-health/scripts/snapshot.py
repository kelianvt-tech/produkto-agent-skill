#!/usr/bin/env python3
"""Before/after snapshot of a site's key pages, for a theme, platform or app change.

    python3 snapshot.py take  <urls.txt> <out.json>
    python3 snapshot.py compare <before.json> <after.json> [<changes.md>]

urls.txt: one URL per line, all on one host, '#' starts a comment. 'take' reads each page as plain HTML
(no JavaScript), plus robots.txt and the sitemaps it lists. 'compare' prints what changed, worst first,
and writes changes.md if a path is given. Exit code 1 when something marked 'Fix now' changed.
It only reads public pages. It never sends a crawler's name, so firewall rules aimed at real crawlers
are not tested here. Standard library only.
"""
import gzip
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = 'ProduktoAgentSkill/2.0 snapshot (+https://getprodukto.com/free-skill)'  # honest name: script reads that pretend to be a browser get blocked
ORDER = ('Fix now', 'Fix next', 'Worth doing', 'Leave it')


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Encoding': 'gzip'})
    try:
        r = urllib.request.urlopen(req, timeout=25)
    except urllib.error.HTTPError as e:
        r = e
    except OSError as e:
        return {'status': 0, 'final': url, 'xrobots': '', 'body': '', 'error': str(e)}
    raw = r.read()
    if raw[:2] == b'\x1f\x8b':
        raw = gzip.decompress(raw)
    return {'status': r.getcode(), 'final': r.geturl(),
            'xrobots': ', '.join(r.headers.get_all('X-Robots-Tag') or []).lower(),
            'body': raw.decode('utf-8', 'replace')}


def attrs(tag):
    return {k.lower(): html.unescape(v.strip('"\'')) for k, v in
            re.findall(r'([\w:-]+)\s*=\s*("[^"]*"|\'[^\']*\'|[^\s>]+)', tag)}


def clean(s):
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', s)).split())


def ld_types(blob):
    found = []

    def walk(x):
        if isinstance(x, dict):
            t = x.get('@type')
            found.extend(t if isinstance(t, list) else [t] if t else [])
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    try:
        walk(json.loads(blob))
    except ValueError:
        return ['(broken JSON-LD)']
    return [str(t) for t in found]


def read_page(url):
    r = fetch(url)
    body, final = r['body'], r['final']
    host = urllib.parse.urlsplit(final).netloc
    no_js = re.sub(r'(?is)<script\b.*?</script>', ' ', body)
    metas = [attrs(m) for m in re.findall(r'(?is)<meta\s[^>]*>', no_js)]
    links = [attrs(m) for m in re.findall(r'(?is)<link\s[^>]*>', no_js)]
    anchors = [attrs(m).get('href', '') for m in re.findall(r'(?is)<a\s[^>]*>', no_js)]
    robots = ' '.join(m.get('content', '') for m in metas
                      if m.get('name', '').lower() in ('robots', 'googlebot')).lower()
    canon = [urllib.parse.urljoin(final, l.get('href', '')) for l in links
             if 'canonical' in l.get('rel', '').lower().split()]
    text_part = re.sub(r'(?is)<(head|style|noscript|template)\b.*?</\1>', ' ', no_js)
    return {
        'status': r['status'], 'final_url': final, 'error': r.get('error'),
        'robots_meta': robots, 'x_robots': r['xrobots'],
        'noindex': bool(re.search(r'\b(noindex|none)\b', robots + ' ' + r['xrobots'])),
        'canonical': canon[0] if canon else None, 'canonical_count': len(canon),
        'title': clean((re.findall(r'(?is)<title[^>]*>(.*?)</title>', body) or [''])[0]),
        'description': next((m.get('content', '') for m in metas if m.get('name', '').lower() == 'description'), None),
        'h1': [clean(h) for h in re.findall(r'(?is)<h1\b[^>]*>(.*?)</h1>', no_js)],
        'words': len(clean(text_part).split()),
        'internal_links': sum(1 for a in anchors if a and not a.startswith('#')
                              and urllib.parse.urlsplit(urllib.parse.urljoin(final, a)).netloc == host),
        'hreflang': sorted(l.get('hreflang', '').lower() for l in links if l.get('hreflang')),
        'schema': sorted(set(t for b in re.findall(r'(?is)<script[^>]*ld\+json[^>]*>(.*?)</script>', body)
                             for t in ld_types(b))),
    }


def sitemap_urls(url, depth=0):
    xml = fetch(url)['body']
    locs = [html.unescape(x) for x in re.findall(r'<loc>\s*(.*?)\s*</loc>', xml)]
    if '<sitemapindex' in xml and depth == 0:
        return sum(sitemap_urls(l, 1) for l in locs)
    return len(locs)


def robots_rules(text):
    """Every allow/disallow line, keyed by each user-agent of its group: {'googlebot|disallow:/x', ...}."""
    out, agents, rules_seen = set(), [], False
    for line in text.splitlines():
        key, _, val = line.split('#', 1)[0].strip().partition(':')
        key, val = key.strip().lower(), val.strip()
        if key == 'user-agent':
            agents = [val.lower()] if rules_seen else agents + [val.lower()]
            rules_seen = False
        elif key in ('allow', 'disallow'):
            rules_seen = True
            out |= {'%s|%s:%s' % (a, key, val) for a in agents}
    return out


def take(list_file, out_file):
    urls = [l.strip() for l in open(list_file) if l.strip() and not l.strip().startswith('#')]
    if not urls:
        sys.exit('No URLs in ' + list_file)
    origin = '{0.scheme}://{0.netloc}'.format(urllib.parse.urlsplit(urls[0]))
    rb = fetch(origin + '/robots.txt')
    robots = rb['body'] if rb['status'] == 200 else ''
    maps = re.findall(r'(?im)^\s*sitemap:\s*(\S+)', robots) or [origin + '/sitemap.xml']
    snap = {'taken': time.strftime('%Y-%m-%d %H:%M'), 'origin': origin,
            'robots_status': rb['status'], 'robots_txt': robots,
            'sitemap_urls': sum(sitemap_urls(m) for m in maps), 'pages': {}}
    for u in urls:
        snap['pages'][u] = read_page(u)
        time.sleep(1)  # be gentle with the site
    json.dump(snap, open(out_file, 'w'), indent=1)
    print('Saved %d pages to %s' % (len(urls), out_file))


def compare(a_file, b_file, md_file=None):
    a, b = json.load(open(a_file)), json.load(open(b_file))
    rows = []

    def add(level, where, what, before, after):
        rows.append((level, where, what, before, after))

    for r in sorted(robots_rules(b['robots_txt']) - robots_rules(a['robots_txt'])):
        agent, rule = r.split('|', 1)
        if rule.startswith('disallow:') and rule != 'disallow:':
            add('Fix now' if agent in ('*', 'googlebot', 'bingbot') else 'Fix next', 'robots.txt', 'new block', '', r)
    for r in sorted(robots_rules(a['robots_txt']) - robots_rules(b['robots_txt'])):
        if '|allow:' in r:
            add('Fix next', 'robots.txt', 'allow rule removed', r, '')
    broken = lambda s: s == 0 or s >= 500
    if broken(b['robots_status']) and not broken(a['robots_status']):
        add('Fix now', 'robots.txt', 'status', a['robots_status'], b['robots_status'])
    s0, s1 = a['sitemap_urls'], b['sitemap_urls']
    if s1 < 0.9 * s0:
        add('Fix now' if s1 == 0 else 'Fix next', 'sitemaps', 'URL count', s0, s1)

    for url, o in a['pages'].items():
        n = b['pages'].get(url)
        if not n:
            add('Fix next', url, 'page', 'in the before snapshot', 'missing from the after one')
            continue
        if o['status'] == 200 and n['status'] != 200:
            add('Fix now', url, 'status', o['status'], n['status'])
        if n['noindex'] != o['noindex']:
            add('Fix now' if n['noindex'] else 'Fix next', url, 'noindex', o['noindex'], n['noindex'])
        if n['canonical'] != o['canonical']:
            away = n['canonical'] not in (None, n['final_url'])
            add('Fix now' if away else 'Fix next', url, 'canonical', o['canonical'], n['canonical'])
        if n['final_url'] != o['final_url']:
            home = urllib.parse.urlsplit(n['final_url']).path in ('', '/')
            add('Fix now' if home and url.rstrip('/') != b['origin'] else 'Fix next', url, 'redirects to',
                o['final_url'], n['final_url'])
        for k in ('title', 'h1', 'hreflang'):
            if n[k] != o[k]:
                add('Fix next', url, k, o[k], n[k])
        lost = sorted(set(o['schema']) - set(n['schema']))
        if lost:
            add('Fix next', url, 'structured data types lost', lost, '')
        if o['internal_links'] and n['internal_links'] < 0.7 * o['internal_links']:
            add('Fix next', url, 'internal links', o['internal_links'], n['internal_links'])
        if n['description'] != o['description']:
            add('Worth doing', url, 'meta description', o['description'], n['description'])
        if o['words']:
            drift = abs(n['words'] - o['words']) / o['words']
            if drift > 0.1:
                add('Fix next' if drift > 0.3 else 'Leave it', url, 'words in the HTML', o['words'], n['words'])

    rows.sort(key=lambda r: ORDER.index(r[0]))
    lines = ['# What changed: %s' % a['origin'], '',
             'Before: %s. After: %s.' % (a['taken'], b['taken']), '']
    if not rows:
        lines.append('No changes found in the fields this snapshot reads.')
    else:
        lines += ['| Label | Where | What | Before | After |', '|---|---|---|---|---|']
        lines += ['| %s | %s | %s | %s | %s |' % tuple(str(x).replace('|', '/') for x in r) for r in rows]
    lines += ['', 'Confirm every "Fix now" by hand (view the page source, Search Console URL Inspection) before '
              'acting: a firewall page or a timeout looks like a change too.']
    print('\n'.join(lines))
    if md_file:
        open(md_file, 'w').write('\n'.join(lines) + '\n')
    return 1 if any(r[0] == 'Fix now' for r in rows) else 0


if __name__ == '__main__':
    args = sys.argv[1:]
    if len(args) == 3 and args[0] == 'take':
        take(args[1], args[2])
    elif len(args) in (3, 4) and args[0] == 'compare':
        sys.exit(compare(*args[1:]))
    else:
        sys.exit(__doc__)
