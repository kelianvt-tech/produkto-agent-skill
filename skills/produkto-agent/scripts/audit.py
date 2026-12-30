#!/usr/bin/env python3
"""Run the mechanical parts of a full audit from a domain.

    python3 audit.py <site-url> [folder]

Writes company.json, collects isolated Claude answers when that is possible,
scores them, diagnoses lost prompts, checks the site, and writes report.md.
It never invents answers and never publishes or sends anything. Recommendation
labels still need a reader: if they are missing, the report says so.
Standard library only.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def run(script, args):
    cmd = [sys.executable, os.path.join(HERE, script)] + args
    print('+', ' '.join(cmd))
    return subprocess.run(cmd).returncode


def domain_of(url):
    url = url.strip()
    url = url.replace('https://', '').replace('http://', '')
    return url.split('/')[0].lower()


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    site = sys.argv[1]
    folder = sys.argv[2] if len(sys.argv) == 3 else os.path.join('produkto', domain_of(site))
    os.makedirs(folder, exist_ok=True)
    steps = [
        ('company.py', [site, folder]),
        ('collect.py', [folder]),
    ]
    for script, args in steps:
        code = run(script, args)
        if script == 'company.py' and code != 0:
            return code
        if script == 'collect.py' and code not in (0, 3, 4):
            return code
    if os.path.exists(os.path.join(folder, 'answers.jsonl')):
        run('label.py', [folder])
        run('score.py', [folder])
        run('diagnose.py', [folder])
        run('pages.py', [folder])
    run('site_check.py', [site, folder])
    if os.path.exists(os.path.join(folder, 'score.json')):
        run('report.py', [folder])
    print('Audit files are in', folder)
    print('If answers were collected, fill recommended lines in labels.md, then run:')
    print('python3 scripts/label.py %s --apply' % folder)
    print('python3 scripts/score.py %s' % folder)
    print('python3 scripts/diagnose.py %s' % folder)
    print('python3 scripts/pages.py %s' % folder)
    print('python3 scripts/report.py %s' % folder)
    return 0


if __name__ == '__main__':
    sys.exit(main())
