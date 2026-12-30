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
import diagnose  # noqa: E402
import label  # noqa: E402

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


DOC_PROMPTS = '''## Discovery
1. [p01] best issue tracker for a 20 person software team
   type: best · words: category · MONEY
2. [p02] how do we stop losing bugs in Slack
   type: problem · words: buyer

## Named prompts
1. [b01] what is Northwind Issues
   type: named
'''


def test_collect_parses_prompts_and_refuses_to_simulate(monkeypatch=None):
    d = tempfile.mkdtemp()
    open(os.path.join(d, 'prompts.md'), 'w').write(DOC_PROMPTS)
    prompts = collect.parse_prompts(d)
    assert [p['id'] for p in prompts] == ['p01', 'p02', 'b01']
    assert prompts[0]['prompt'] == 'best issue tracker for a 20 person software team'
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


def test_isolation_plan_works_without_api_key_when_safe_mode_exists():
    old_key = os.environ.pop('ANTHROPIC_API_KEY', None)
    try:
        plan = collect.isolation_plan(
            help_text='--bare --safe-mode --strict-mcp-config --disable-slash-commands '
                      '--no-session-persistence --tools --allowedTools --permission-prompts --output-format',
            exe='/usr/bin/claude')
    finally:
        if old_key is not None:
            os.environ['ANTHROPIC_API_KEY'] = old_key
    assert plan['ok'] is True
    assert plan['mode'] == 'safe-mode'
    assert '--safe-mode' in plan['flags']
    assert '--bare' not in plan['flags']
    cmd = collect.build_cmd(plan, 'best issue tracker for a small software team')
    assert '--tools' in cmd and 'WebSearch,WebFetch' in cmd
    assert '--allowedTools' in cmd
    assert cmd[cmd.index('-p') + 1].startswith('best issue tracker')


def test_isolation_plan_does_not_require_bare_or_api_key():
    old_key = os.environ.pop('ANTHROPIC_API_KEY', None)
    try:
        plan = collect.isolation_plan(help_text='--bare -p --print', exe='/usr/bin/claude')
    finally:
        if old_key is not None:
            os.environ['ANTHROPIC_API_KEY'] = old_key
    assert plan['ok'] is True
    assert plan['mode'] == 'temp-dir'
    assert '--bare' not in (plan['cmd_prefix'] or [])


def _fake_claude(tmpdir, body):
    path = os.path.join(tmpdir, 'claude')
    with open(path, 'w') as f:
        f.write('#!/usr/bin/env python3\n' + body)
    os.chmod(path, 0o755)
    return path


def test_collect_closes_stdin_strips_nested_env_and_captures_stdout_errors():
    d = tempfile.mkdtemp()
    log = os.path.join(d, 'claude-log.json')
    fake = _fake_claude(d, '''
import json, os, sys
if "--help" in sys.argv:
    print("--safe-mode --strict-mcp-config --disable-slash-commands --no-session-persistence --tools --allowedTools --permission-prompts --output-format")
    raise SystemExit(0)
stdin = sys.stdin.read()
json.dump({
    "argv": sys.argv[1:],
    "stdin": stdin,
    "cwd": os.getcwd(),
    "claudecode": os.environ.get("CLAUDECODE"),
    "entrypoint": os.environ.get("CLAUDE_CODE_ENTRYPOINT"),
    "cwd_files": os.listdir("."),
}, open(%r, "w"))
if "FAILPLEASE" in " ".join(sys.argv):
    print("Not logged in · Please run /login")
    raise SystemExit(1)
print("Northwind Issues is a common pick for a small software team.")
print("https://northwind.example/pricing")
''' % log)
    open(os.path.join(d, 'prompts.md'), 'w').write(DOC_PROMPTS)
    old_which, old_help = collect.which_claude, collect.claude_help
    collect.which_claude = lambda: fake
    collect.claude_help = lambda exe=None: (
        '--safe-mode --strict-mcp-config --disable-slash-commands --no-session-persistence '
        '--tools --allowedTools --permission-prompts --output-format')
    os.environ['CLAUDECODE'] = '1'
    os.environ['CLAUDE_CODE_ENTRYPOINT'] = 'cli'
    try:
        code = collect.main([d, '--limit', '1', '--concurrency', '1', '--timeout', '10'])
    finally:
        collect.which_claude = old_which
        collect.claude_help = old_help
        os.environ.pop('CLAUDECODE', None)
        os.environ.pop('CLAUDE_CODE_ENTRYPOINT', None)
    assert code == 0
    rec = json.load(open(log))
    assert rec['stdin'] == ''
    assert rec['claudecode'] is None
    assert rec['entrypoint'] is None
    assert rec['cwd_files'] == []
    assert '--safe-mode' in rec['argv']
    assert '--tools' in rec['argv'] and 'WebSearch,WebFetch' in rec['argv']
    rows = [json.loads(line) for line in open(os.path.join(d, 'answers.jsonl')) if line.strip()]
    assert rows[0]['engine'] == 'claude-isolated'
    assert 'Northwind Issues' in rows[0]['text']
    assert rows[0]['cited'] == ['https://northwind.example/pricing']

    # stdout errors are kept
    plan = collect.isolation_plan(
        help_text='--safe-mode --tools --allowedTools --output-format', exe=fake)
    bad = collect.ask_one('FAILPLEASE', plan, timeout=10)
    assert bad['ok'] is False
    assert 'Not logged in' in (bad['error'] or '')


def test_collect_rows_flow_into_scoring():
    d = tempfile.mkdtemp()
    fake = _fake_claude(d, '''
import sys
if "--help" in sys.argv:
    print("--safe-mode --tools --allowedTools --output-format")
    raise SystemExit(0)
print("For a small team, Rival Board and Northwind Issues are common picks.")
print("https://northwind.example/pricing")
print("https://lists.example/best")
''')
    open(os.path.join(d, 'prompts.md'), 'w').write(DOC_PROMPTS)
    json.dump({
        'origin': 'https://northwind.example', 'name': 'Northwind Issues',
        'aliases': ['Northwind'], 'competitors': {'Rival Board': 'rival.example'},
    }, open(os.path.join(d, 'company.json'), 'w'))
    old_which, old_help = collect.which_claude, collect.claude_help
    collect.which_claude = lambda: fake
    collect.claude_help = lambda exe=None: '--safe-mode --tools --allowedTools --output-format'
    try:
        code = collect.main([d, '--limit', '2', '--concurrency', '1', '--timeout', '10'])
    finally:
        collect.which_claude = old_which
        collect.claude_help = old_help
    assert code == 0
    subprocess.run([sys.executable, os.path.join(SCRIPTS, 'score.py'), d], check=True, capture_output=True)
    out = json.load(open(os.path.join(d, 'score.json')))
    assert out['discovery_answers'] == 2
    assert out['named_prompt_answers'] == 0
    assert out['mentioned']['count'] == 2
    assert out['own_site_cited']['count'] == 2
    names = [c[0] for c in out['competitors']]
    assert 'Rival Board' in names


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


class DiagnoseSite(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        pages = {
            '/best': '<html><body><h1>Best issue trackers</h1><p>Rival Board is the usual pick for software teams.</p><p>%s</p></body></html>' % ('More detail. ' * 400),
            '/rival': '<html><body><h1>Rival Board</h1><p>Rival Board pricing starts at $10. Built for software teams.</p></body></html>',
            '/compare/issue-tracker-software-team': '<html><head><title>Issue tracker for a software team</title></head><body><h1>Issue tracker for a software team</h1><p>Northwind Issues is built for a software team that needs an issue tracker.</p></body></html>',
            '/about': '<html><head><title>About Northwind</title></head><body><h1>About</h1><p>We make software for teams.</p></body></html>',
        }
        body = pages.get(self.path.split('?')[0])
        if not body:
            self.send_response(404)
            self.end_headers()
            return
        data = body.encode()
        self.send_response(200)
        self.send_header('Content-Type', 'text/html')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def test_diagnose_finds_mention_gap_and_existing_page():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), DiagnoseSite)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = 'http://127.0.0.1:%d' % srv.server_address[1]
    d = tempfile.mkdtemp()
    json.dump({
        'origin': 'https://northwind.example', 'name': 'Northwind Issues',
        'aliases': ['Northwind'],
        'competitors': {'Rival Board': {'domain': '127.0.0.1', 'aliases': []}},
        'pages': [{'url': 'https://northwind.example/about',
                   'title': 'About Northwind', 'kind': 'about',
                   'text': 'We make software for teams.'}],
        'sitemap_urls': ['https://northwind.example/about',
                         base + '/compare/issue-tracker-software-team'],
    }, open(os.path.join(d, 'company.json'), 'w'))
    rows = [{
        'id': 'p01', 'question': 'best issue tracker for a software team',
        'engine': 'fixture', 'text': 'Rival Board is the usual pick.',
        'cited': [base + '/best', base + '/rival'],
        'recommended': ['Rival Board'],
    }]
    open(os.path.join(d, 'answers.jsonl'), 'w').write(json.dumps(rows[0]) + '\n')
    json.dump({'by_answer': [{'id': 'p01', 'prompt': 'best issue tracker for a software team',
                              'named_prompt': False, 'mentioned': False, 'recommended': False,
                              'competitors_mentioned': ['Rival Board']}]},
              open(os.path.join(d, 'score.json'), 'w'))
    try:
        subprocess.run([sys.executable, os.path.join(SCRIPTS, 'diagnose.py'), d, '--fetch', '4'],
                       check=True, capture_output=True)
    finally:
        srv.shutdown()
    out = json.load(open(os.path.join(d, 'diagnosis.json')))
    assert out['lost_prompts'] == 1
    assert out['pages_read'] >= 1
    gap = out['diagnoses'][0]
    assert gap['own_page'] is None
    urls = [item['url'] for item in gap['page_shortlist']]
    assert any('issue-tracker-software-team' in u for u in urls)
    assert 'Shortlist only' in gap['gap']
    extract = ''
    pages_dir = os.path.join(d, 'pages')
    for name in os.listdir(pages_dir):
        extract += open(os.path.join(pages_dir, name)).read()
    assert 'More detail.' in extract
    md = open(os.path.join(d, 'diagnosis.md')).read()
    assert 'why the company loses' in md
    assert 'shortlists' in md
    assert 'full saved page text' in md
    assert '\u2014' not in md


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
    json.dump({'diagnoses': [{'id': 'p01', 'prompt': 'best issue tracker',
                              'mentioned': False, 'recommended': False,
                              'own_page': {'url': 'https://northwind.example/compare/best-issue-trackers',
                                           'verified': True},
                              'gap': 'Cited lists name Rival Board and not Northwind Issues.'}]},
              open(os.path.join(d, 'diagnosis.json'), 'w'))
    json.dump({'isolation': 'needs-api-key', 'reason': 'no key', 'answers_saved': 0, 'simulated': False},
              open(os.path.join(d, 'collect-status.json'), 'w'))
    open(os.path.join(d, 'answers.jsonl'), 'w').write('')
    os.makedirs(os.path.join(d, 'fixes'))
    open(os.path.join(d, 'fixes', 'robots-pricing.md'), 'w').write('draft\n')
    open(os.path.join(d, 'fixes', 'edit-best-issue-trackers.md'), 'w').write('draft\n')
    subprocess.run([sys.executable, os.path.join(SCRIPTS, 'report.py'), d], check=True, capture_output=True)
    md = open(os.path.join(d, 'report.md')).read()
    assert 'Verdict' in md and 'Rival Board' in md
    assert '## Top fixes' in md
    assert '| # | Action | Evidence | Prompts | Draft |' in md
    assert 'robots-pricing.md' in md
    assert 'edit-best-issue-trackers.md' in md
    assert 'Edit https://northwind.example/compare/best-issue-trackers' in md
    assert '## Why the company lost' in md
    assert '## Method' in md
    assert md.index('## Top fixes') < md.index('## Method')
    assert 'Isolated Claude collection did not run' in md
    assert 'done-for-you service' in md
    assert 'https://getprodukto.com/#request' in md
    assert 'works on placements' in md
    assert '\u2014' not in md


def test_match_own_page_uses_sitemap_and_skips_generic_about():
    pages = diagnose.page_pool({
        'pages': [{'url': 'https://northwind.example/about', 'title': 'About Northwind',
                   'text': 'We make software for teams.'}],
        'sitemap_urls': [
            'https://northwind.example/about',
            'https://northwind.example/compare/issue-tracker-software-team',
        ],
    })
    short = diagnose.shortlist_pages('best issue tracker for a software team', pages)
    assert short and any('issue-tracker-software-team' in item['url'] for item in short)
    assert all(item['verified'] is False for item in short)
    none = diagnose.shortlist_pages('payroll tax filing for agencies', pages)
    assert none == []


def test_shortlist_keeps_sitemap_url_when_crawled_page_has_more_body_text():
    pages = diagnose.page_pool({
        'pages': [{'url': 'https://northwind.example/compare/best-crm-for-software-teams',
                   'title': 'Best CRM for software teams',
                   'text': 'software teams issue tracker compare agencies ' * 40}],
        'sitemap_urls': [
            'https://northwind.example/compare/best-crm-for-software-teams',
            'https://northwind.example/compare/best-issue-tracker-software',
        ],
    })
    short = diagnose.shortlist_pages('best issue tracker for a software team', pages)
    urls = [item['url'] for item in short]
    assert any('best-issue-tracker-software' in u for u in urls)


def test_report_does_not_edit_an_unverified_page():
    d = tempfile.mkdtemp()
    json.dump({'origin': 'https://northwind.example', 'name': 'Northwind Issues'},
              open(os.path.join(d, 'company.json'), 'w'))
    json.dump({'discovery_answers': 1, 'mentioned': {'count': 0, 'of': 1},
               'own_site_cited': {'count': 0, 'of': 1},
               'competitors': [['Rival Board', 1]],
               'by_answer': [{'id': 'p01', 'prompt': 'best issue tracker', 'mentioned': False,
                              'recommended': False, 'own_site_cited': False, 'named_prompt': False}]},
              open(os.path.join(d, 'score.json'), 'w'))
    json.dump({'diagnoses': [{'id': 'p01', 'prompt': 'best issue tracker',
                              'mentioned': False, 'recommended': False,
                              'own_page': {'url': 'https://northwind.example/about', 'verified': False},
                              'page_shortlist': [{'url': 'https://northwind.example/about'}],
                              'gap': 'Shortlist only.'}]},
              open(os.path.join(d, 'diagnosis.json'), 'w'))
    open(os.path.join(d, 'answers.jsonl'), 'w').write('')
    subprocess.run([sys.executable, os.path.join(SCRIPTS, 'report.py'), d], check=True, capture_output=True)
    md = open(os.path.join(d, 'report.md')).read()
    assert 'Edit https://northwind.example/about' not in md
    assert 'Pick the company page for: best issue tracker' in md


def test_score_recommended_counts_as_mentioned_and_hides_zero_share():
    d = tempfile.mkdtemp()
    json.dump({'origin': 'https://northwind.example', 'name': 'Northwind Issues',
               'competitors': {'Rival Board': 'rival.example'}},
              open(os.path.join(d, 'company.json'), 'w'))
    rows = [{
        'id': 'p01', 'question': 'best issue tracker', 'engine': 'fixture',
        'text': 'Several tools exist.', 'cited': [],
        'recommended': ['Northwind Issues', 'Rival Board'],
    }]
    open(os.path.join(d, 'answers.jsonl'), 'w').write(json.dumps(rows[0]) + '\n')
    subprocess.run([sys.executable, os.path.join(SCRIPTS, 'score.py'), d], check=True, capture_output=True)
    out = json.load(open(os.path.join(d, 'score.json')))
    assert out['mentioned']['count'] == 1
    assert out['recommended']['count'] == 1
    assert all(c > 0 for _, c in out['competitors'])
    assert all(v > 0 for v in out['share_of_voice'].values())
    md = open(os.path.join(d, 'score.md')).read()
    assert '| Rival Board | 0 |' not in md


def test_label_sheet_and_apply():
    d = tempfile.mkdtemp()
    json.dump({'origin': 'https://northwind.example', 'name': 'Northwind Issues',
               'competitors': {'Rival Board': 'rival.example'}},
              open(os.path.join(d, 'company.json'), 'w'))
    row = {'id': 'p01', 'question': 'best issue tracker', 'engine': 'fixture',
           'text': 'Rival Board and Northwind Issues are common picks.', 'cited': []}
    open(os.path.join(d, 'answers.jsonl'), 'w').write(json.dumps(row) + '\n')
    label.write_sheet(d)
    sheet = open(os.path.join(d, 'labels.md')).read()
    assert 'Northwind Issues' in sheet and 'Rival Board' in sheet
    open(os.path.join(d, 'labels.md'), 'w').write(sheet.replace('recommended:\n', 'recommended: Rival Board, Northwind Issues\n'))
    label.apply_sheet(d)
    saved = json.loads(open(os.path.join(d, 'answers.jsonl')).read().splitlines()[0])
    assert saved['recommended'] == ['Rival Board', 'Northwind Issues']
    assert saved['company_named'] is True


def test_collect_default_asks_discovery_and_named_prompts():
    d = tempfile.mkdtemp()
    lines = ['## Discovery']
    for i in range(1, 17):
        lines.append('%d. [p%02d] discovery prompt number %d for a software team' % (i, i, i))
        lines.append('   type: best · words: category')
    lines += ['', '## Named prompts']
    for i in range(1, 5):
        lines.append('%d. [b%02d] what is Northwind Issues named prompt %d' % (i, i, i))
        lines.append('   type: named')
    open(os.path.join(d, 'prompts.md'), 'w').write('\n'.join(lines) + '\n')
    prompts = collect.parse_prompts(d)
    assert len(prompts) == 20
    assert sum(1 for p in prompts if p['named']) == 4
    fake = _fake_claude(d, '''
import sys
if "--help" in sys.argv:
    print("--safe-mode --tools --allowedTools --output-format")
    raise SystemExit(0)
print("A saved answer for scoring.")
print("https://northwind.example/")
''')
    old_which, old_help = collect.which_claude, collect.claude_help
    collect.which_claude = lambda: fake
    collect.claude_help = lambda exe=None: '--safe-mode --tools --allowedTools --output-format'
    try:
        code = collect.main([d, '--concurrency', '1', '--timeout', '10'])
    finally:
        collect.which_claude = old_which
        collect.claude_help = old_help
    assert code == 0
    rows = [json.loads(line) for line in open(os.path.join(d, 'answers.jsonl')) if line.strip()]
    assert len(rows) == 20
    assert sorted(r['id'] for r in rows) == ['b01', 'b02', 'b03', 'b04'] + ['p%02d' % i for i in range(1, 17)]
    status = json.load(open(os.path.join(d, 'collect-status.json')))
    assert status['prompts_found'] == 20
    assert status['answers_saved'] == 20


if __name__ == '__main__':
    tests = [v for k, v in sorted(globals().items()) if k.startswith('test_') and callable(v)]
    for t in tests:
        t()
        print('ok', t.__name__)
    print('%d passed' % len(tests))
