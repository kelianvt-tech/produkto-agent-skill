"""Offline tests for the helper scripts: no network.  Run: python3 skills/produkto-agent/scripts/tests/test_scripts.py (or pytest)"""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(HERE)
sys.path.insert(0, SCRIPTS)

import store  # noqa: E402
import site_check  # noqa: E402

PAGE = '''<html lang="en"><head><title>Kit | Acme</title>
<meta name="description" content="A small pod that watches for falls.">
<script type="application/ld+json">{"@context":"https://schema.org","@graph":[
 {"@type":"Organization","name":"Acme","sameAs":["https://youtube.com/@acme"]},
 {"@type":"Product","name":"Acme Kit","category":"Home monitoring","description":"Three pods.",
  "offers":{"@type":"AggregateOffer","lowPrice":"100","highPrice":"149","priceCurrency":"USD",
  "availability":"https://schema.org/InStock"}}]}</script></head>
<body><header>menu</header><h1>Acme Kit</h1><p>Three pods for one home.</p></body></html>'''


def test_kind_of_reads_the_path():
    assert store.kind_of('https://a.com/') == 'home'
    assert store.kind_of('https://a.com/products/blue-mug') == 'product'
    assert store.kind_of('https://a.com/collections/mugs') == 'collection'
    assert store.kind_of('https://a.com/about/') == 'about'
    assert store.kind_of('https://a.com/guides/how-to') == 'article'
    assert store.kind_of('https://a.com/pricing') == 'pricing'
    assert store.kind_of('https://a.com/returns') == 'policy'


def test_structured_data_gives_product_price_and_brand_types():
    items = store._jsonld(PAGE)
    types = {t for d in items for t in store._types(d)}
    assert {'organization', 'product'} <= types
    prod = next(d for d in items if 'product' in store._types(d))
    assert store._offer(prod) == (100.0, 149.0, 'USD', 'InStock')


def test_meta_and_text_helpers():
    assert store._meta(PAGE, 'description') == 'A small pod that watches for falls.'
    assert 'Three pods' in store.text(PAGE)


def test_focus_skips_gift_cards_and_spreads_types():
    def p(h, t, n=1):
        return {'handle': h, 'type': t, 'available': True, 'price_min': 10.0, 'variants': n,
                'created_at': '2026-01-01', 'title': h}
    prods = [p('a', 'Mug', 3), p('b', 'Mug'), p('c', 'Coffee', 2), p('gift-card', 'Gift Card')]
    prods[3]['title'] = 'Gift Card'
    focus = store.pick_focus(prods, 3)
    assert 'gift-card' not in focus and focus[0] == 'a' and 'c' in focus


def test_robots_rules_longest_match():
    groups = site_check.robots_groups('User-agent: *\nDisallow: /\n\nUser-agent: GPTBot\nAllow: /\nDisallow: /private\n')
    assert site_check.allowed(groups, 'GPTBot', '/products/x')
    assert not site_check.allowed(groups, 'GPTBot', '/private/x')
    assert not site_check.allowed(groups, 'PerplexityBot', '/products/x')


def test_score_writes_a_report():
    d = tempfile.mkdtemp()
    json.dump({'origin': 'https://acme.com', 'name': 'Acme'}, open(os.path.join(d, 'store.json'), 'w'))
    rows = [
        {'question': 'best fall sensor', 'product': 'kit', 'engine': 'claude-web',
         'named': [{'brand': 'Rival'}, {'brand': 'Acme'}], 'store_named': True, 'store_position': 2,
         'cited': ['https://www.list.com/best']},
        {'question': 'fall sensor no wearable', 'product': 'kit', 'engine': 'claude-web',
         'named': [{'brand': 'Rival'}], 'store_named': False, 'store_position': None,
         'cited': ['https://list.com/best']},
    ]
    with open(os.path.join(d, 'answers.jsonl'), 'w') as f:
        f.write('\n'.join(json.dumps(r) for r in rows))
    subprocess.run([sys.executable, os.path.join(SCRIPTS, 'score.py'), d], check=True, capture_output=True)
    md = open(os.path.join(d, 'score.md')).read()
    assert 'Rival' in md and 'list.com' in md


if __name__ == '__main__':
    tests = [v for k, v in sorted(globals().items()) if k.startswith('test_') and callable(v)]
    for t in tests:
        t()
        print('ok', t.__name__)
    print('%d passed' % len(tests))
