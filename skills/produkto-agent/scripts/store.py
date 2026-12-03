#!/usr/bin/env python3
"""Read an online store's public catalog and write store.json.

    python3 store.py <store-url> <output-folder>

Shopify stores publish /meta.json (name, country, currency) and /products.json (the catalog). Both are public
and read once, politely. Anything else (not Shopify, blocked, empty) is reported so the agent can read the
store by hand instead. Standard library only.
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

UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) ProduktoAgentSkill/1.0 (+https://getprodukto.com/free-skill)'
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
        store['catalog_error'] = ('Could not read %s/products.json (HTTP %s). The store may not be on Shopify or '
                                  'may block it. Read the homepage and product pages by hand.' % (origin, s))
        print(store['catalog_error'])
    else:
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
