#!/usr/bin/env python3
"""Read a company's public site and write company.json (and store.json for older runs).

    python3 company.py <site-url> <output-folder>

Software and other company sites are the default. Shopify catalog endpoints are requested only after
the homepage (or a store-like path) shows the site is a shop. company.json says which mode it ended in:
  "company"  no product catalog: work from the homepage and key pages
  "store"    a product catalog was found (Shopify, or Product markup with prices)
Standard library only.
"""
import html
import json
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = 'ProduktoSkill/2.1 (+https://getprodukto.com/free-skill)'
MAX_PAGES = 8
FOCUS = 6
SITE_PAGES = 14
SITEMAP_FILE_CAP = 80
URL_KEEP_CAP = 8000

STORE_HINT = re.compile(
    r'cdn\.shopify\.com|Shopify\.theme|myshopify\.com|woocommerce|wp-content/plugins/woocommerce|'
    r'"@type"\s*:\s*"Product"|/collections/|/cart\.js|Shopify\.shop',
    re.I)

KIND_RULES = [
    ('product', r'/(products?|shop|store|p|item|buy)/[^/]+'),
    ('collection', r'/(collections?|categor(y|ies)|c)/'),
    ('pricing', r'/(pricing|plans|price)(/|$)'),
    ('compare', r'/(compare|comparison|vs|versus|alternatives?)(/|$)|-vs-|-alternatives?'),
    ('features', r'/(features?|product|platform|solutions?|use-cases?|integrations?)(/|$)'),
    ('docs', r'/(docs?|documentation|developers?|api|help|guides?|learn)(/|$)'),
    ('about', r'/(about|our-story|story|company|team|mission)(/|$)'),
    ('contact', r'/(contact|support|faq)(/|$)'),
    ('policy', r'/(shipping|returns?|refund|warranty|privacy|terms|legal|policies)(/|$)'),
    ('article', r'/(blog|news|journal|guides?|learn|resources|articles?|posts?)/.'),
    ('service', r'/(services?|industries)(/|$)'),
]
READ_ORDER = ['pricing', 'features', 'compare', 'docs', 'product', 'service', 'about',
              'collection', 'contact', 'article', 'policy', 'other']
STORE_READ_ORDER = ['product', 'collection', 'pricing', 'about', 'article', 'contact',
                    'policy', 'docs', 'features', 'compare', 'service', 'other']


def _tls():
    """Without ALPN, Shopify's bot protection answers 429 to /products.json."""
    ctx = ssl.create_default_context()
    ctx.set_alpn_protocols(['http/1.1'])
    return ctx


def get_with_headers(url, timeout=20, tries=2, ua=None, limit=8_000_000):
    req = urllib.request.Request(url, headers={
        'User-Agent': ua or UA,
        'Accept': 'application/json,text/html,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Encoding': 'identity',
    })
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=_tls()) as r:
                raw = r.read(limit)
                return r.status, r.geturl(), raw.decode('utf-8', 'replace'), dict(r.headers)
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt + 1 < tries:
                time.sleep(10 * (attempt + 1))
                continue
            body = ''
            try:
                body = e.read(200_000).decode('utf-8', 'replace')
            except Exception:
                pass
            return e.code, url, body, dict(e.headers or {})
        except (urllib.error.URLError, OSError, ValueError) as e:
            return 0, url, str(e), {}
    return 0, url, '', {}


def get(url, timeout=20, tries=2):
    s, final, body, _ = get_with_headers(url, timeout=timeout, tries=tries)
    return s, final, body


def get_patient(url, timeout=20, tries=3):
    """Same as get, with short waits on HTTP 429. Gives up and returns the last status."""
    last = (0, url, '')
    for attempt in range(tries):
        s, final, body, _ = get_with_headers(url, timeout=timeout, tries=1)
        last = (s, final, body)
        if s != 429:
            return last
        time.sleep(3 * (attempt + 1))
    return last


def origin_of(url):
    url = url.strip()
    if not re.match(r'^https?://', url, re.I):
        url = 'https://' + url
    u = urllib.parse.urlsplit(url)
    return '%s://%s' % (u.scheme.lower(), (u.hostname or '').lower())


def host_of(url):
    h = (urllib.parse.urlsplit(url if '://' in (url or '') else 'https://' + (url or '')).hostname or '').lower()
    return h[4:] if h.startswith('www.') else h


def text(body_html, limit=1200):
    t = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', body_html or '', flags=re.S | re.I)
    t = re.sub(r'<br\s*/?>|</p>|</li>|</h\d>', '\n', t, flags=re.I)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    t = re.sub(r'[ \t]+', ' ', t)
    t = re.sub(r'\n\s*\n+', '\n', t).strip()
    return t[:limit]


def price(p):
    vals = []
    for v in p.get('variants') or []:
        try:
            vals.append(float(v.get('price')))
        except (TypeError, ValueError):
            pass
    return (min(vals), max(vals)) if vals else (None, None)


def slim(origin, p):
    lo, hi = price(p)
    opts = [{'name': o.get('name'), 'values': (o.get('values') or [])[:12]} for o in p.get('options') or []
            if (o.get('name') or '').lower() != 'title']
    return {
        'title': p.get('title'), 'handle': p.get('handle'), 'url': '%s/products/%s' % (origin, p.get('handle')),
        'type': (p.get('product_type') or '').strip() or 'Other', 'vendor': p.get('vendor'),
        'tags': (p.get('tags') if isinstance(p.get('tags'), list) else
                 [t.strip() for t in (p.get('tags') or '').split(',') if t.strip()])[:15],
        'price_min': lo, 'price_max': hi, 'options': opts,
        'available': any(v.get('available', True) for v in p.get('variants') or []),
        'variants': len(p.get('variants') or []), 'created_at': p.get('created_at'),
        'image': ((p.get('images') or [{}])[0] or {}).get('src'),
        'description': text(p.get('body_html')),
    }


NOT_PRODUCTS = re.compile(r'gift ?card|e-?gift|shipping protection|route protection|package protection|insurance|'
                          r'returns? coverage|warranty|donation|donate|sample|swatch|tip\b|deposit|service fee', re.I)


def is_product(p):
    return not NOT_PRODUCTS.search('%s %s' % (p.get('title') or '', p.get('type') or ''))


def pick_focus(products, n=FOCUS):
    groups = {}
    for p in products:
        if p['available'] and p['price_min'] not in (None, 0.0) and is_product(p):
            groups.setdefault(p['type'], []).append(p)
    order = sorted(groups, key=lambda t: -len(groups[t]))
    for t in order:
        groups[t].sort(key=lambda p: (-p['variants'], p['created_at'] or ''), reverse=False)
    out, i = [], 0
    while len(out) < n and any(groups[t][i:i + 1] for t in order):
        for t in order:
            if i < len(groups[t]) and len(out) < n:
                out.append(groups[t][i]['handle'])
        i += 1
    return out


def kind_of(url):
    path = urllib.parse.urlsplit(url).path.lower() or '/'
    if path in ('/', ''):
        return 'home'
    for k, rx in KIND_RULES:
        if re.search(rx, path):
            return k
    return 'other'


def looks_like_store(body, url=''):
    path = urllib.parse.urlsplit(url).path.lower()
    if re.search(r'/(products|collections|cart|shop)(/|$)', path):
        return True
    return bool(STORE_HINT.search(body or ''))


def sitemap_inventory(origin):
    """Walk robots.txt sitemaps and indexes. Count every URL found. Cap only the kept sample."""
    s, _, robots = get(origin + '/robots.txt')
    maps = re.findall(r'(?im)^\s*sitemap:\s*(\S+)', robots if s == 200 else '') or [origin + '/sitemap.xml']
    seen_maps, queue = set(), list(maps)
    urls, lastmods, files_read, errors = [], [], 0, []
    seen_urls = set()
    while queue and files_read < SITEMAP_FILE_CAP:
        m = queue.pop(0)
        if m in seen_maps:
            continue
        seen_maps.add(m)
        s, _, body = get(m)
        files_read += 1
        if s != 200:
            errors.append('%s HTTP %s' % (m, s))
            continue
        locs = [html.unescape(u) for u in re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', body)]
        if '<sitemapindex' in body.lower():
            for sub in locs:
                if sub not in seen_maps:
                    queue.append(sub)
            continue
        entries = re.findall(r'<url>(.*?)</url>', body, re.S | re.I) or ['<loc>%s</loc>' % u for u in locs]
        for e in entries:
            loc_m = re.search(r'<loc>\s*([^<\s]+)', e)
            if not loc_m:
                continue
            u = html.unescape(loc_m.group(1))
            if u in seen_urls:
                continue
            seen_urls.add(u)
            urls.append(u)
            lm = re.search(r'<lastmod>\s*([^<\s]+)', e)
            if lm:
                lastmods.append(lm.group(1)[:10])
    complete = not queue
    bare = lambda u: re.sub(r'^www\.', '', (urllib.parse.urlsplit(u).hostname or '').lower())
    keep = [u for u in urls if bare(u) == bare(origin) and not re.search(r'\.(jpe?g|png|webp|gif|pdf|xml)$', u, re.I)]
    return {
        'urls': keep[:URL_KEEP_CAP],
        'url_count': len(keep),
        'url_count_all_hosts': len(urls),
        'count_complete': complete,
        'files_read': files_read,
        'files_queued_left': len(queue),
        'urls_with_lastmod': len(lastmods),
        'newest_lastmod': max(lastmods) if lastmods else None,
        'distinct_lastmod_dates': len(set(lastmods)),
        'errors': errors[:12],
        'sitemaps': list(seen_maps),
    }


def sitemap_urls(origin, limit=400):
    inv = sitemap_inventory(origin)
    return inv['urls'][:limit]


def _jsonld(body):
    items = []
    for raw in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', body, re.S | re.I):
        try:
            data = json.loads(html.unescape(raw.strip()))
        except ValueError:
            continue
        stack = data if isinstance(data, list) else [data]
        while stack:
            d = stack.pop()
            if isinstance(d, list):
                stack += d
            elif isinstance(d, dict):
                if '@graph' in d:
                    stack += d['@graph'] if isinstance(d['@graph'], list) else [d['@graph']]
                items.append(d)
    return items


def _types(d):
    t = d.get('@type')
    return [x.lower() for x in (t if isinstance(t, list) else [t]) if isinstance(x, str)]


def _meta(body, name):
    m = re.search(r'<meta[^>]+(?:name|property)=["\']%s["\'][^>]*content=["\']([^"\']*)' % re.escape(name), body, re.I) or \
        re.search(r'<meta[^>]+content=["\']([^"\']*)["\'][^>]*(?:name|property)=["\']%s["\']' % re.escape(name), body, re.I)
    return html.unescape(m.group(1)).strip() if m else None


def _first(rx, body):
    m = re.search(rx, body, re.S | re.I)
    return text(m.group(1), 200) if m else None


def _offer(d):
    offers = d.get('offers')
    offers = offers if isinstance(offers, list) else [offers] if offers else []
    prices, cur, avail = [], None, None
    for o in offers:
        if not isinstance(o, dict):
            continue
        for k in ('price', 'lowPrice', 'highPrice'):
            try:
                prices.append(float(str(o.get(k)).replace(',', '')))
            except (TypeError, ValueError):
                pass
        cur = cur or o.get('priceCurrency')
        avail = avail or (str(o.get('availability') or '').rsplit('/', 1)[-1] or None)
    return (min(prices) if prices else None, max(prices) if prices else None, cur, avail)


def read_page(url):
    s, final, body = get(url)
    page = {'url': final if s == 200 else url, 'status': s, 'kind': kind_of(url)}
    if s != 200 or '<' not in body:
        return page, [], []
    ld = _jsonld(body)
    page.update(title=_first(r'<title[^>]*>(.*?)</title>', body), h1=_first(r'<h1[^>]*>(.*?)</h1>', body),
                meta_description=_meta(body, 'description'), structured_data=sorted({t for d in ld for t in _types(d)}),
                text=text(re.sub(r'(?is)<(nav|header|footer)[^>]*>.*?</\1>', ' ', body), 1500))
    products = []
    for d in ld:
        if 'product' in _types(d) or 'productgroup' in _types(d):
            lo, hi, cur, avail = _offer(d)
            brand = d.get('brand')
            products.append({
                'title': d.get('name'), 'handle': urllib.parse.urlsplit(page['url']).path.strip('/').split('/')[-1] or
                re.sub(r'[^a-z0-9]+', '-', str(d.get('name') or 'product').lower()).strip('-'),
                'url': d.get('url') or page['url'], 'type': d.get('category') or 'Other',
                'vendor': brand.get('name') if isinstance(brand, dict) else brand,
                'price_min': lo, 'price_max': hi, 'currency': cur, 'available': (avail or 'InStock').lower() != 'outofstock',
                'description': text(d.get('description') or '', 1200) or page.get('text', '')[:1200],
                'from': 'page markup'})
    return page, products, ld


def pick_pages(urls, n=SITE_PAGES, store=False):
    by_kind = {}
    for u in urls:
        by_kind.setdefault(kind_of(u), []).append(u)
    order = STORE_READ_ORDER if store else READ_ORDER
    pick, i = [], 0
    while len(pick) < n and any(i < len(by_kind.get(k, [])) for k in order):
        for k in order:
            lst = by_kind.get(k, [])
            if i < len(lst) and len(pick) < n:
                pick.append(lst[i])
        i += 1
    return pick, by_kind


def read_site(origin, company, store=False):
    s, final, body = get(origin)
    if s != 200:
        company['site_error'] = 'Could not read the homepage (HTTP %s).' % s
        return body
    inv = sitemap_inventory(origin)
    urls = list(inv['urls'])
    if len(urls) < 5:
        bare = re.sub(r'^www\.', '', urllib.parse.urlsplit(origin).hostname or '')
        for href in re.findall(r'<a[^>]+href=["\']([^"\'#]+)', body, re.I):
            u = urllib.parse.urljoin(origin + '/', html.unescape(href)).split('?')[0]
            if re.sub(r'^www\.', '', urllib.parse.urlsplit(u).hostname or '') == bare and u not in urls:
                urls.append(u)
    pick, by_kind = pick_pages(urls, store=store)
    pages, products, seen = [], [], set()
    home, prods, ld = read_page(origin + '/')
    pages.append(home)
    for d in ld:
        types = _types(d)
        if 'organization' in types or 'corporation' in types or 'softwareapplication' in types:
            company.setdefault('name', d.get('name'))
            if d.get('sameAs'):
                company['same_as'] = d.get('sameAs') if isinstance(d.get('sameAs'), list) else [d['sameAs']]
        if 'onlinestore' in types:
            company.setdefault('name', d.get('name'))
    allp = list(prods)
    for u in pick:
        if u.rstrip('/') == origin.rstrip('/'):
            continue
        pg, pr, _ = read_page(u)
        pages.append(pg)
        allp += pr
        time.sleep(0.4)
    for p in allp:
        key = (p['title'], p['url'])
        if p['title'] and key not in seen:
            seen.add(key)
            products.append(p)
    company.update(
        name=company.get('name') or _meta(body, 'og:site_name') or home.get('title'),
        description=company.get('description') or _meta(body, 'description') or _meta(body, 'og:description'),
        language=(_first(r'<html[^>]*\blang=["\']([^"\']+)', body) or None),
        sitemap_pages=inv['url_count'],
        sitemap_count_complete=inv['count_complete'],
        sitemap_newest_lastmod=inv['newest_lastmod'],
        sitemap_urls=urls,
        page_kinds={k: len(v) for k, v in by_kind.items()},
        pages=pages,
    )
    for p in products:
        p['vendor'] = p.get('vendor') or company.get('name')
    if products:
        company['currency'] = company.get('currency') or next((p['currency'] for p in products if p.get('currency')), None)
        company.update(products=products, product_count=len(products),
                       focus=[p['handle'] for p in products if p['available']][:FOCUS])
    return body


def load_company(folder):
    for name in ('company.json', 'store.json'):
        path = os.path.join(folder, name)
        try:
            return json.load(open(path))
        except (OSError, ValueError):
            continue
    return {}


def write_company(out_dir, company):
    os.makedirs(out_dir, exist_ok=True)
    payload = json.dumps(company, indent=1, ensure_ascii=False)
    for name in ('company.json', 'store.json'):
        with open(os.path.join(out_dir, name), 'w') as f:
            f.write(payload)


def shopify_catalog(origin, company):
    s, final, body = get(origin + '/meta.json')
    if s == 200 and body.lstrip().startswith('{'):
        try:
            m = json.loads(body)
        except ValueError:
            m = {}
        if m:
            origin = 'https://' + (m.get('domain') or urllib.parse.urlsplit(final).hostname)
            company.update(platform='shopify', origin=origin, name=m.get('name') or company.get('name'),
                           country=m.get('country'), currency=m.get('currency'),
                           description=m.get('description') or company.get('description'),
                           ships_to=m.get('ships_to_countries'))
    products, page = [], 1
    while page <= MAX_PAGES:
        s, _, body = get_patient('%s/products.json?limit=250&page=%d' % (origin, page))
        if s != 200 or not body.lstrip().startswith('{'):
            break
        try:
            batch = json.loads(body).get('products') or []
        except ValueError:
            break
        if not batch:
            break
        products += [slim(origin, p) for p in batch]
        page += 1
        time.sleep(1)
    return origin, products, s


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    origin, out_dir = origin_of(sys.argv[1]), sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    company = {'origin': origin, 'platform': 'unknown', 'read_at': time.strftime('%Y-%m-%d %H:%M'),
               'aliases': [], 'competitors': {}, 'not_confused_with': []}

    s, _, home = get(origin)
    store_site = looks_like_store(home if s == 200 else '', origin)
    products = []
    catalog_status = None
    if store_site:
        origin, products, catalog_status = shopify_catalog(origin, company)
        company['origin'] = origin

    if products:
        company['mode'] = 'store'
        types = {}
        for p in products:
            types[p['type']] = types.get(p['type'], 0) + 1
        company.update(platform='shopify', product_count=len(products),
                       variant_count=sum(p['variants'] for p in products),
                       types=dict(sorted(types.items(), key=lambda kv: -kv[1])),
                       focus=pick_focus(products), products=products)
        print('%s: store mode, %d products, %d variants, %d product types, currency %s, country %s.' % (
            company.get('name') or origin, len(products), company['variant_count'], len(types),
            company.get('currency'), company.get('country')))
        print('Suggested focus products:', ', '.join(company['focus']))
    else:
        if store_site:
            company['catalog_note'] = 'Store signals were present, but no Shopify catalog was readable (HTTP %s).' % catalog_status
            if company.get('platform') == 'shopify':
                company['platform'] = 'shopify (catalog blocked)'
        read_site(origin, company, store=store_site)
        if company.get('platform') in (None, 'unknown') or not store_site:
            company['platform'] = company.get('platform') if company.get('platform') not in (None, 'unknown') else 'other'
        company['mode'] = 'store' if (store_site or company.get('products')) else 'company'
        if company.get('site_error'):
            print(company['site_error'], 'Read the homepage and key pages by hand (references/company-json.md).')
        else:
            print('%s: %s mode, %d pages in the sitemap%s, %d read, %d products with price markup.' % (
                company.get('name') or origin, company['mode'], company.get('sitemap_pages', 0),
                '' if company.get('sitemap_count_complete', True) else ' (count incomplete: sitemap file cap reached)',
                len(company.get('pages', [])), len(company.get('products') or [])))
            print('Page kinds:', ', '.join('%s %d' % kv for kv in company.get('page_kinds', {}).items()) or 'none')

    write_company(out_dir, company)
    print('Wrote', os.path.join(out_dir, 'company.json'))


if __name__ == '__main__':
    main()
