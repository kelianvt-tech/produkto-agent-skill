#!/usr/bin/env python3
"""Call the DataForSEO API (optional, paid by the person who runs it).

    python3 dfs.py balance
    python3 dfs.py call <api-path> <request.json | -> [--out result.json] [--log produkto/<domain>/dataforseo-log.csv]

Credentials come from the environment, never from a file in the project:
    export DATAFORSEO_LOGIN=...      export DATAFORSEO_PASSWORD=...
(the API login and password from app.dataforseo.com/api-access). They are never printed.

`call` posts the request (a JSON list of tasks, or one task object), prints a short summary to stderr,
writes the full answer to --out (or stdout), and adds one line per call to --log with the date, path,
number of tasks and the cost DataForSEO reported. Standard library only.
"""
import base64
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.request

API = 'https://api.dataforseo.com'


def _auth():
    login, pw = os.environ.get('DATAFORSEO_LOGIN'), os.environ.get('DATAFORSEO_PASSWORD')
    if not login or not pw:
        sys.exit('Set DATAFORSEO_LOGIN and DATAFORSEO_PASSWORD first (see the docstring).')
    return 'Basic ' + base64.b64encode(('%s:%s' % (login, pw)).encode()).decode()


def request(path, body=None):
    url = API + '/' + path.lstrip('/')
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method='POST' if data else 'GET', headers={
        'Authorization': _auth(), 'Content-Type': 'application/json',
        'User-Agent': 'ProduktoAgentSkill/2.0 (+https://getprodukto.com/free-skill)'})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return json.loads(r.read().decode('utf-8', 'replace'))
    except urllib.error.HTTPError as e:
        try:
            return json.loads(e.read().decode('utf-8', 'replace'))
        except ValueError:
            return {'status_code': e.code, 'status_message': str(e)}


def summary(res):
    tasks = res.get('tasks') or []
    bad = [t for t in tasks if t.get('status_code') != 20000]
    return {'status': res.get('status_code'), 'message': res.get('status_message'), 'tasks': len(tasks),
            'failed': len(bad), 'first_error': (bad[0].get('status_message') if bad else None),
            'cost': res.get('cost')}


def main(argv):
    if not argv or argv[0] not in ('balance', 'call'):
        sys.exit(__doc__)
    if argv[0] == 'balance':
        res = request('/v3/appendix/user_data')
        try:
            money = res['tasks'][0]['result'][0]['money']
            print('Balance: $%s' % money.get('balance'))
        except (KeyError, IndexError, TypeError):
            print(json.dumps(summary(res)))
        return
    if len(argv) < 3:
        sys.exit(__doc__)
    path, src = argv[1], argv[2]
    opts = dict(zip(argv[3::2], argv[4::2]))
    body = json.load(sys.stdin if src == '-' else open(src))
    if isinstance(body, dict):
        body = [body]
    res = request(path, body)
    s = summary(res)
    if s['status'] != 20000:
        print('DataForSEO refused the call: %s %s' % (s['status'], s['message']), file=sys.stderr)
    print('DataForSEO %s: %s tasks, %s failed, cost $%s%s' % (
        path, s['tasks'], s['failed'], s['cost'], (' (first error: %s)' % s['first_error']) if s['failed'] else ''),
        file=sys.stderr)
    out = json.dumps(res, indent=1, ensure_ascii=False)
    if opts.get('--out'):
        open(opts['--out'], 'w').write(out)
    else:
        print(out)
    if opts.get('--log'):
        new = not os.path.exists(opts['--log'])
        with open(opts['--log'], 'a', newline='') as f:
            w = csv.writer(f)
            if new:
                w.writerow(['when', 'path', 'tasks', 'failed', 'cost_usd'])
            w.writerow([time.strftime('%Y-%m-%d %H:%M'), path, s['tasks'], s['failed'], s['cost']])


if __name__ == '__main__':
    main(sys.argv[1:])
