"""Offline tests for the helper scripts: no network.  Run: python3 skills/produkto-agent/scripts/tests/test_scripts.py"""
import http.server
import json
import os
import subprocess
import sys
import tempfile
import threading

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(HERE)
sys.path.insert(0, SCRIPTS)

import company  # noqa: E402
import site_check  # noqa: E402
import score  # noqa: E402
import collect  # noqa: E402

PAGE = '''<html lang="en"><head><title>Kit | Acme</title>
<meta name="description" content="A small pod that watches for falls.">
<link rel="canonical" href="https://acme.example/kit">
<script type="application/ld+json">{"@context":"https://schema.org","@graph":[
 {"@type":"Organization","name":"Acme","sameAs":["https://youtube.com/@acme"]},
 {"@type":"Product","name":"Acme Kit","category":"Home monitoring","description":"Three pods.",
  "offers":{"@type":"AggregateOffer","lowPrice":"100","highPrice":"149","priceCurrency":"USD",
  "availability":"https://schema.org/InStock"}}]}</script></head>
<body><header>menu</header><h1>Acme Kit</h1><p>Three pods for one home. Plans from $100.</p></body></html>'''

SOFTWARE = '''<html lang="en"><head><title>Northwind Issues</title>
<meta name="description" content="Issue tracking for software teams.">
<link rel="canonical" href="/">
<script type="application/ld+json">{"@type":"SoftwareApplication","name":"Northwind Issues"}</script>
</head><body><h1>Northwind Issues</h1><p>Track work for a software team. Plans from $8 per user.</p></body></html>'''


def test_kind_of_reads_the_path():
    assert company.kind_of('https://a.com/') == 'home'
    assert company.kind_of('https://a.com/products/blue-mug') == 'product'
    assert company.kind_of('https://a.com/collections/mugs') == 'collection'
    assert company.kind_of('https://a.com/about/') == 'about'
    assert company.kind_of('https://a.com/guides/how-to') == 'docs'
    assert company.kind_of('https://a.com/pricing') == 'pricing'
    assert company.kind_of('https://a.com/returns') == 'policy'
    assert company.kind_of('https://a.com/compare/linear') == 'compare'
    assert company.kind_of('https://a.com/features') == 'features'
    assert company.kind_of('https://a.com/docs/start') == 'docs'


def test_structured_data_gives_product_price_and_brand_types():
    items = company._jsonld(PAGE)
    types = {t for d in items for t in company._types(d)}
    assert {'organization', 'product'} <= types
    prod = next(d for d in items if 'product' in company._types(d))
    assert company._offer(prod) == (100.0, 149.0, 'USD', 'InStock')


def test_meta_and_text_helpers():
    assert company._meta(PAGE, 'description') == 'A small pod that watches for falls.'
    assert 'Three pods' in company.text(PAGE)


def test_focus_skips_gift_cards_and_spreads_types():
    def p(h, t, n=1):
        return {'handle': h, 'type': t, 'available': True, 'price_min': 10.0, 'variants': n,
                'created_at': '2026-01-01', 'title': h}
    prods = [p('a', 'Mug', 3), p('b', 'Mug'), p('c', 'Coffee', 2), p('gift-card', 'Gift Card')]
    prods[3]['title'] = 'Gift Card'
    focus = company.pick_focus(prods, 3)
    assert 'gift-card' not in focus and focus[0] == 'a' and 'c' in focus


def test_store_detection_needs_a_shop_signal():
    assert not company.looks_like_store(SOFTWARE, 'https://northwind.example/')
    assert company.looks_like_store('<script src="https://cdn.shopify.com/s/files/1/x.js"></script>',
                                    'https://shop.example/')
    assert company.looks_like_store('', 'https://shop.example/products/mug')


def test_robots_rules_longest_match():
    groups = site_check.robots_groups('User-agent: *\nDisallow: /\n\nUser-agent: GPTBot\nAllow: /\nDisallow: /private\n')
    assert site_check.allowed(groups, 'GPTBot', '/pricing')
    assert not site_check.allowed(groups, 'GPTBot', '/private/x')
    assert not site_check.allowed(groups, 'OAI-SearchBot', '/pricing')


def test_canonical_and_price_helpers():
    assert site_check.canonical_of(SOFTWARE, 'https://northwind.example/pricing') == 'https://northwind.example/'
    assert site_check.PRICE_RE.search('Plans from $8 per user')
    page = site_check.page_text(SOFTWARE)
    assert 'Track work' in page


def _write_answers(folder, rows, profile):
    json.dump(profile, open(os.path.join(folder, 'company.json'), 'w'))
    with open(os.path.join(folder, 'answers.jsonl'), 'w') as f:
        f.write('\n'.join(json.dumps(r) for r in rows))


def test_score_discovery_excludes_named_prompts_and_tracks_three_signals():
    d = tempfile.mkdtemp()
    rows = [
        {'id': 'p01', 'question': 'best issue tracker for a small software team',
         'engine': 'claude-isolated', 'sample': 1,
         'text': 'For a small team, Northwind Issues and Rival Board are common picks. See https://northwind.example/pricing and https://lists.example/best.',
         'cited': ['https://northwind.example/pricing', 'https://lists.example/best'],
         'recommended': ['Rival Board', 'Northwind Issues']},
        {'id': 'p01', 'question': 'best issue tracker for a small software team',
         'engine': 'claude-isolated', 'sample': 2,
         'text': 'Rival Board is the usual pick. https://lists.example/best',
         'cited': ['https://lists.example/best'],
         'recommended': ['Rival Board']},
        {'id': 'p02', 'question': 'alternatives to Rival Board',
         'engine': 'claude-isolated',
         'text': 'People also look at Northwind Issues. https://northwind.example/',
         'cited': ['https://northwind.example/'],
         'recommended': ['Northwind Issues']},
        {'id': 'b01', 'question': 'what is Northwind Issues', 'named_prompt': True,
         'engine': 'claude-isolated',
         'text': 'Northwind Issues is an issue tracker. https://northwind.example/',
         'cited': ['https://northwind.example/'],
         'recommended': ['Northwind Issues']},
    ]
    _write_answers(d, rows, {
        'origin': 'https://northwind.example', 'name': 'Northwind Issues',
        'aliases': ['Northwind'], 'competitors': {'Rival Board': 'rival.example'},
    })
    subprocess.run([sys.executable, os.path.join(SCRIPTS, 'score.py'), d], check=True, capture_output=True)
    out = json.load(open(os.path.join(d, 'score.json')))
    assert out['discovery_answers'] == 3
    assert out['named_prompt_answers'] == 1
    assert out['mentioned']['count'] == 2
    assert out['own_site_cited']['count'] == 2
    assert out['recommended']['count'] == 2
    assert out['samples'][0]['samples'] == 2
    assert out['samples'][0]['disagree'] is True
    names = [c[0] for c in out['competitors']]
    assert 'Rival Board' in names
    md = open(os.path.join(d, 'score.md')).read()
    assert 'Discovery prompts only' in md
    assert 'Northwind Issues' in md


def test_score_aliases_collisions_and_old_store_fields():
    d = tempfile.mkdtemp()
    json.dump({'origin': 'https://lumen.example', 'name': 'Lumen'}, open(os.path.join(d, 'store.json'), 'w'))
    rows = [
        {'question': 'best auth api', 'engine': 'claude-web',
         'named': [{'brand': 'Rival'}, {'brand': 'Lumen'}], 'store_named': True, 'store_position': 2,
         'cited': ['https://www.list.com/best']},
        {'question': 'auth for startups', 'engine': 'claude-web',
         'named': [{'brand': 'Rival'}], 'store_named': False, 'store_position': None,
         'cited': ['https://list.com/best']},
        {'id': 'p03', 'question': 'login for saas', 'engine': 'claude-isolated',
         'text': 'Lumen Technologies sells fiber and telecom. Another option is Keystone.',
         'cited': []},
    ]
    with open(os.path.join(d, 'answers.jsonl'), 'w') as f:
        f.write('\n'.join(json.dumps(r) for r in rows))
    profile = json.load(open(os.path.join(d, 'store.json')))
    profile['not_confused_with'] = [{'name': 'Lumen Technologies', 'domain': 'lumen.com',
                                     'terms': ['fiber', 'telecom']}]
    json.dump(profile, open(os.path.join(d, 'store.json'), 'w'))
    subprocess.run([sys.executable, os.path.join(SCRIPTS, 'score.py'), d], check=True, capture_output=True)
    out = json.load(open(os.path.join(d, 'score.json')))
    assert out['store_named'] == out['company_named']
    assert out['mentioned']['count'] == 1
    skipped = [s for s in out['by_answer'] if s.get('collisions_skipped')]
    assert skipped and skipped[0]['mentioned'] is False
    md = open(os.path.join(d, 'score.md')).read()
    assert 'Rival' in md and 'list.com' in md


def test_score_strips_urls_before_matching_names():
    hit, _, _ = score.mentioned_in('See https://northwind.example/pricing for plans.', ['Northwind'])
    assert hit is False
    hit, _, _ = score.mentioned_in('Northwind is a common pick.', ['Northwind'])
    assert hit is True


def test_collect_parses_prompts_and_refuses_to_simulate(monkeypatch=None):
    d = tempfile.mkdtemp()
    open(os.path.join(d, 'prompts.md'), 'w').write(
        '## Discovery\n'
        '1. [p01] best issue tracker for a small software team\n'
        '   type: best\n'
        '2. [p02] alternatives to Rival Board\n'
        '## Named prompts\n'
        '1. [b01] what is Northwind Issues\n'
    )
    prompts = collect.parse_prompts(d)
    assert [p['id'] for p in prompts] == ['p01', 'p02', 'b01']
    assert prompts[2]['named'] is True
    old = collect.which_claude
    collect.which_claude = lambda: None
    try:
        code = collect.main([d, '--limit', '2'])
    finally:
        collect.which_claude = old
    assert code == 3
    status = json.load(open(os.path.join(d, 'collect-status.json')))
    assert status['simulated'] is False
    assert status['answers_saved'] == 0
    assert not os.path.exists(os.path.join(d, 'answers.jsonl'))


class FixtureSite(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        path = self.path.split('?')[0]
        if path == '/robots.txt':
            body = 'User-agent: *\nAllow: /\nSitemap: http://%s/sitemap.xml\n' % self.headers.get('Host')
            return self._send(200, body, 'text/plain')
        if path == '/sitemap.xml':
            host = 'http://%s' % self.headers.get('Host')
            urls = ['/', '/pricing', '/features', '/compare/rival', '/docs/start', '/about', '/privacy']
            items = ''.join('<url><loc>%s%s</loc><lastmod>2026-0%d-01</lastmod></url>' % (
                host, u, (i % 8) + 1) for i, u in enumerate(urls))
            extra = ''.join('<url><loc>%s/blog/post-%d</loc><lastmod>2026-03-01</lastmod></url>' % (host, i)
                            for i in range(30))
            return self._send(200, '<?xml version="1.0"?><urlset>%s%s</urlset>' % (items, extra), 'application/xml')
        if path == '/llms.txt':
            return self._send(404, 'missing', 'text/plain')
        pages = {
            '/': SOFTWARE,
            '/pricing': SOFTWARE.replace('href="/"', 'href="/pricing"').replace(
                'Track work for a software team. Plans from $8 per user.',
                'Starter is $8 per user each month. Team is $16 per user.'),
            '/features': SOFTWARE.replace('href="/"', 'href="/features"'),
            '/compare/rival': SOFTWARE.replace('href="/"', 'href="/compare/rival"'),
            '/docs/start': SOFTWARE.replace('href="/"', 'href="/docs/start"'),
            '/about': SOFTWARE.replace('href="/"', 'href="/about"'),
            '/privacy': SOFTWARE.replace('href="/"', 'href="/privacy"'),
        }
        if path.startswith('/blog/'):
            return self._send(200, SOFTWARE, 'text/html')
        if path in pages:
            html = pages[path]
            if path == '/pricing':
                html = html.replace('<link rel="canonical" href="/">',
                                    '<link rel="canonical" href="/pricing">')
            return self._send(200, html, 'text/html')
        return self._send(404, 'no', 'text/plain')

    def _send(self, status, body, ctype):
        data = body.encode()
        self.send_response(status)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def test_site_check_crawls_key_pages_and_counts_large_sitemap():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), FixtureSite)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = 'http://127.0.0.1:%d' % srv.server_address[1]
    folder = tempfile.mkdtemp()
    json.dump({'origin': base, 'name': 'Northwind Issues', 'mode': 'company'},
              open(os.path.join(folder, 'company.json'), 'w'))
    try:
        subprocess.run([sys.executable, os.path.join(SCRIPTS, 'site_check.py'), base, folder],
                       check=True, capture_output=True)
    finally:
        srv.shutdown()
    res = json.load(open(os.path.join(folder, 'site-check.json')))
    assert res['sitemap']['url_count'] >= 37
    assert res['sitemap']['count_complete'] is True
    kinds = {p['kind'] for p in res['pages']}
    assert 'pricing' in kinds and 'features' in kinds
    pricing = next(p for p in res['pages'] if p['kind'] == 'pricing')
    assert pricing['status'] == 200
    assert pricing['canonical_matches'] is True
    assert pricing['pricing_visible'] is True
    assert pricing['noindex'] is False
    md = open(os.path.join(folder, 'site-check.md')).read()
    assert 'Crawler user-agent fetch' in md
    assert 'not proof of a block' in md
    assert '37' in md or str(res['sitemap']['url_count']) in md


def test_sitemap_inventory_does_not_silently_drop_the_count():
    inv = {
        'urls': ['https://a.example/%d' % i for i in range(10)],
        'url_count': 12000,
        'count_complete': True,
        'files_read': 4,
        'urls_with_lastmod': 12000,
        'newest_lastmod': '2026-12-01',
        'distinct_lastmod_dates': 12,
        'sitemaps': ['https://a.example/sitemap.xml'],
    }
    report = site_check.sitemap_report(inv)
    assert report['url_count'] == 12000
    assert 'full total' in report['note']
    incomplete = dict(inv, count_complete=False, files_read=80)
    report = site_check.sitemap_report(incomplete)
    assert report['count_complete'] is False
    assert 'incomplete' in report['note']


def test_report_writes_from_measured_files():
    d = tempfile.mkdtemp()
    json.dump({'origin': 'https://northwind.example', 'name': 'Northwind Issues'},
              open(os.path.join(d, 'company.json'), 'w'))
    json.dump({'discovery_answers': 3, 'mentioned': {'count': 2, 'of': 3},
               'own_site_cited': {'count': 2, 'of': 3},
               'recommended': {'count': 1, 'of': 3},
               'named_prompt_answers': 1,
               'competitors': [['Rival Board', 2]],
               'sites': [['lists.example', 2]],
               'by_answer': [{'prompt': 'best issue tracker', 'mentioned': False,
                              'recommended': False, 'own_site_cited': False, 'named_prompt': False}]},
              open(os.path.join(d, 'score.json'), 'w'))
    json.dump({'problems': ['OAI-SearchBot is blocked on /pricing in robots.txt.']},
              open(os.path.join(d, 'site-check.json'), 'w'))
    json.dump({'isolation': 'needs-api-key', 'reason': 'no key', 'answers_saved': 0, 'simulated': False},
              open(os.path.join(d, 'collect-status.json'), 'w'))
    open(os.path.join(d, 'answers.jsonl'), 'w').write('')
    subprocess.run([sys.executable, os.path.join(SCRIPTS, 'report.py'), d], check=True, capture_output=True)
    md = open(os.path.join(d, 'report.md')).read()
    assert 'Verdict' in md and 'Rival Board' in md
    assert 'Isolated Claude collection did not run' in md
    assert '\u2014' not in md


if __name__ == '__main__':
    tests = [v for k, v in sorted(globals().items()) if k.startswith('test_') and callable(v)]
    for t in tests:
        t()
        print('ok', t.__name__)
    print('%d passed' % len(tests))
