#!/usr/bin/env python3
"""Read a brand's public site (and, for an online store, its catalog) and write store.json.

    python3 store.py <site-url> <output-folder>

Shopify stores publish /meta.json (name, country, currency) and /products.json (the catalog); both are read
once, politely. Any other site (or a store that blocks those) is read from its homepage and sitemap: the
key pages (about, pricing, product or service pages) and the structured data they carry (Organization,
Product with price and availability). store.json says which mode it ended in:
  "store"  a product catalog was found (Shopify, or Product markup on the site's own pages)
  "brand"  no catalog: work at brand level from the pages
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

UA = 'ProduktoAgentSkill/2.0 (+https://getprodukto.com/free-skill)'  # an honest name: Shopify blocks scripts that pretend to be a browser
MAX_PAGES = 8            # 250 products a page
FOCUS = 6


def _tls():
    """Without ALPN, Shopify's bot protection answers 429 to /products.json."""
    ctx = ssl.create_default_context()
    ctx.set_alpn_protocols(['http/1.1'])
    return ctx


def get(url, timeout=20, tries=2):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'application/json,text/html;q=0.9'})
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=_tls()) as r:
                return r.status, r.geturl(), r.read(8_000_000).decode('utf-8', 'replace')
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt + 1 < tries:
                time.sleep(10 * (attempt + 1))
                continue
            return e.code, url, ''
        except (urllib.error.URLError, OSError, ValueError) as e:
            return 0, url, str(e)


def origin_of(url):
    url = url.strip()
    if not re.match(r'^https?://', url, re.I):
        url = 'https://' + url
    u = urllib.parse.urlsplit(url)
    return '%s://%s' % (u.scheme.lower(), (u.hostname or '').lower())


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
    """Spread the focus over the main product types: the biggest types first, inside a type the in-stock product
    with the most variants (a rough proxy for a main line), newest on ties."""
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


SITE_PAGES = 14          # pages read from the sitemap when the site isn't a Shopify catalog
KIND_RULES = [           # first match wins, on the address path
    ('product', r'/(products?|shop|store|p|item|buy)/[^/]+'),
    ('collection', r'/(collections?|categor(y|ies)|c)/'),
    ('pricing', r'/(pricing|plans|price)'),
    ('about', r'/(about|our-story|story|company|team|mission)'),
    ('contact', r'/(contact|support|help|faq)'),
    ('policy', r'/(shipping|returns?|refund|warranty|privacy|terms|legal|policies)'),
    ('article', r'/(blog|news|journal|guides?|learn|resources|articles?|posts?)/.'),
    ('service', r'/(services?|solutions?|features?|product|platform|use-cases?|industries)'),
]
READ_ORDER = ['product', 'pricing', 'service', 'about', 'collection', 'contact', 'article', 'policy', 'other']


def kind_of(url):
    path = urllib.parse.urlsplit(url).path.lower() or '/'
    if path in ('/', ''):
        return 'home'
    for k, rx in KIND_RULES:
        if re.search(rx, path):
            return k
    return 'other'


def sitemap_urls(origin, limit=400):
    """Addresses from the sitemaps listed in robots.txt, else /sitemap.xml; follows one level of index."""
    s, _, robots = get(origin + '/robots.txt')
    maps = re.findall(r'(?im)^\s*sitemap:\s*(\S+)', robots if s == 200 else '') or [origin + '/sitemap.xml']
    seen, out = set(), []
    for m in maps[:5]:
        s, _, body = get(m)
        if s != 200:
            continue
        locs = re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', body)
        if '<sitemapindex' in body:
            for sub in locs[:8]:
                s2, _, b2 = get(sub)
                if s2 == 200:
                    locs2 = re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', b2)
                    out += [u for u in locs2 if u not in seen and not seen.add(u)]
        else:
            out += [u for u in locs if u not in seen and not seen.add(u)]
        if len(out) >= limit:
            break
    bare = lambda u: re.sub(r'^www\.', '', (urllib.parse.urlsplit(u).hostname or '').lower())
    keep = [u for u in out if bare(u) == bare(origin) and not re.search(r'\.(jpe?g|png|webp|gif|pdf|xml)$', u, re.I)]
    return keep[:limit]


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


def read_site(origin, store):
    """Brand mode: homepage + the key sitemap pages. Fills store in place."""
    s, final, body = get(origin)
    if s != 200:
        store['site_error'] = 'Could not read the homepage (HTTP %s).' % s
        return
    urls = sitemap_urls(origin)
    if len(urls) < 5:  # tiny or missing sitemap: add the homepage's own links
        bare = re.sub(r'^www\.', '', urllib.parse.urlsplit(origin).hostname or '')
        for href in re.findall(r'<a[^>]+href=["\']([^"\'#]+)', body, re.I):
            u = urllib.parse.urljoin(origin + '/', html.unescape(href)).split('?')[0]
            if re.sub(r'^www\.', '', urllib.parse.urlsplit(u).hostname or '') == bare and u not in urls:
                urls.append(u)
    by_kind = {}
    for u in urls:
        by_kind.setdefault(kind_of(u), []).append(u)
    pick, i = [], 0
    while len(pick) < SITE_PAGES and any(i < len(by_kind.get(k, [])) for k in READ_ORDER):
        for k in READ_ORDER:
            lst = by_kind.get(k, [])
            if i < len(lst) and len(pick) < SITE_PAGES:
                pick.append(lst[i])
        i += 1
    pages, products, seen = [], [], set()
    home, prods, ld = read_page(origin + '/')
    pages.append(home)
    for d in ld:
        if 'organization' in _types(d) or 'onlinestore' in _types(d) or 'corporation' in _types(d):
            store.setdefault('name', d.get('name'))
            store['same_as'] = d.get('sameAs') if isinstance(d.get('sameAs'), list) else ([d['sameAs']] if d.get('sameAs') else [])
    allp = prods
    for u in pick:
        if u.rstrip('/') == origin.rstrip('/'):
            continue
        pg, pr, _ = read_page(u)
        pages.append(pg)
        allp += pr
        time.sleep(0.5)
    for p in allp:
        key = (p['title'], p['url'])
        if p['title'] and key not in seen:
            seen.add(key)
            products.append(p)
    store.update(name=store.get('name') or _meta(body, 'og:site_name') or home.get('title'),
                 description=store.get('description') or _meta(body, 'description') or _meta(body, 'og:description'),
                 language=(_first(r'<html[^>]*\blang=["\']([^"\']+)', body) or None),
                 sitemap_pages=len(urls), page_kinds={k: len(v) for k, v in by_kind.items()}, pages=pages)
    for p in products:
        p['vendor'] = p.get('vendor') or store.get('name')
    if products:
        store['currency'] = store.get('currency') or next((p['currency'] for p in products if p.get('currency')), None)
        store.update(products=products, product_count=len(products),
                     focus=[p['handle'] for p in products if p['available']][:FOCUS])


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    origin, out_dir = origin_of(sys.argv[1]), sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    store = {'origin': origin, 'platform': 'unknown', 'read_at': time.strftime('%Y-%m-%d %H:%M')}

    s, final, body = get(origin + '/meta.json')
    if s == 200 and body.lstrip().startswith('{'):
        m = json.loads(body)
        origin = 'https://' + (m.get('domain') or urllib.parse.urlsplit(final).hostname)
        store.update(platform='shopify', origin=origin, name=m.get('name'), country=m.get('country'),
                     currency=m.get('currency'), description=m.get('description'),
                     ships_to=m.get('ships_to_countries'))

    products, page = [], 1
    while page <= MAX_PAGES:
        s, _, body = get('%s/products.json?limit=250&page=%d' % (origin, page))
        if s != 200 or not body.lstrip().startswith('{'):
            break
        batch = json.loads(body).get('products') or []
        if not batch:
            break
        products += [slim(origin, p) for p in batch]
        page += 1
        time.sleep(1)

    if not products:
        store['catalog_note'] = 'No Shopify catalog at %s/products.json (HTTP %s): read the site instead.' % (origin, s)
        read_site(origin, store)
        store['platform'] = 'shopify (catalog blocked)' if store['platform'] == 'shopify' else 'other'
        store['mode'] = 'store' if store.get('products') else 'brand'
        if store.get('site_error'):
            print(store['site_error'], 'Read the homepage and key pages by hand (references/store-json.md).')
        else:
            print('%s: %s mode, %d pages in the sitemap, %d read, %d products with price markup.' % (
                store.get('name') or origin, store['mode'], store.get('sitemap_pages', 0), len(store.get('pages', [])),
                len(store.get('products') or [])))
            print('Page kinds:', ', '.join('%s %d' % kv for kv in store.get('page_kinds', {}).items()) or 'none')
    else:
        store['mode'] = 'store'
        types = {}
        for p in products:
            types[p['type']] = types.get(p['type'], 0) + 1
        store.update(platform='shopify', product_count=len(products),
                     variant_count=sum(p['variants'] for p in products),
                     types=dict(sorted(types.items(), key=lambda kv: -kv[1])),
                     focus=pick_focus(products), products=products)
        print('%s: %d products, %d variants, %d product types, currency %s, country %s.' % (
            store.get('name') or origin, len(products), store['variant_count'], len(types),
            store.get('currency'), store.get('country')))
        print('Suggested focus products:', ', '.join(store['focus']))

    with open(os.path.join(out_dir, 'store.json'), 'w') as f:
        json.dump(store, f, indent=1, ensure_ascii=False)
    print('Wrote', os.path.join(out_dir, 'store.json'))


if __name__ == '__main__':
    main()
