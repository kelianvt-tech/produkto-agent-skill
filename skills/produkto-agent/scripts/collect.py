#!/usr/bin/env python3
"""Collect genuine Claude answers for the prompts in a run folder.

    python3 collect.py <folder> [--limit 16] [--concurrency 3] [--samples 1]

Each prompt is asked in a fresh `claude -p` process, started from an empty temporary
directory, with web search allowed and with local CLAUDE.md, memory, plugins and
project files kept out when the CLI can do that. Replies are saved word for word.
This script never writes an answer itself. If isolated sessions cannot run, it
records that and exits without filling answers.jsonl with simulated text.
Standard library only.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

ASK = (
    '%s\n\n'
    'Answer as you would for someone asking this in a new chat. '
    'Search the web if you would normally look something up. '
    'Name products and companies when that is part of a useful answer. '
    'End with the URLs you used, one per line.'
)

URL_RE = re.compile(r'https?://[^\s)\]>\"\'<]+')


def which_claude():
    found = shutil.which('claude')
    if found:
        return found
    for cand in (os.path.expanduser('~/.local/bin/claude'), '/usr/local/bin/claude'):
        if os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand
    return None


def claude_help():
    exe = which_claude()
    if not exe:
        return ''
    try:
        p = subprocess.run([exe, '--help'], capture_output=True, text=True, timeout=20)
        return (p.stdout or '') + (p.stderr or '')
    except (OSError, subprocess.TimeoutExpired):
        return ''


def isolation_plan():
    """Decide how isolated a claude -p run can be on this machine."""
    exe = which_claude()
    help_text = claude_help()
    has_bare = '--bare' in help_text
    has_api = bool(os.environ.get('ANTHROPIC_API_KEY'))
    if not exe:
        return {
            'ok': False,
            'mode': 'unavailable',
            'reason': 'The claude command is not on PATH, so isolated Claude sessions cannot run here.',
            'cmd_prefix': None,
        }
    if has_bare and has_api:
        return {
            'ok': True,
            'mode': 'bare',
            'reason': 'Using claude --bare -p from an empty temporary directory, with web search allowed.',
            'cmd_prefix': [exe, '--bare', '-p'],
        }
    if has_bare and not has_api:
        return {
            'ok': False,
            'mode': 'needs-api-key',
            'reason': ('claude --bare is available, but ANTHROPIC_API_KEY is not set. '
                       'Bare mode needs that key. Isolated collection did not run. '
                       'Do not answer the prompts in the auditing session.'),
            'cmd_prefix': None,
        }
    return {
        'ok': True,
        'mode': 'temp-dir',
        'reason': ('claude --bare is not available. Sessions start from an empty temporary directory, '
                   'but user-level Claude instructions or memory may still load. Label the answers '
                   'as possibly contaminated.'),
        'cmd_prefix': [exe, '-p'],
    }


def parse_prompts(folder):
    path = None
    for name in ('prompts.md', 'questions.md'):
        cand = os.path.join(folder, name)
        if os.path.exists(cand):
            path = cand
            break
    if not path:
        return []
    prompts, named = [], False
    n = 0
    for raw in open(path, encoding='utf-8'):
        line = raw.strip()
        if not line:
            continue
        low = line.lower()
        if low.startswith('## ') and any(w in low for w in ('named', 'branded', 'company name')):
            named = True
            continue
        if low.startswith('## '):
            named = False
            continue
        m = re.match(r'^(?:\d+\.\s*)?(?:\[([pb]\d+)\]\s*)?(.+)$', line)
        if not m:
            continue
        text = m.group(2).strip()
        if text.lower().startswith(('type:', 'page:', 'words:', 'stage:', 'value:', 'demand:')):
            continue
        if line.startswith('#') or line.startswith('|') or line.startswith('```'):
            continue
        if not re.match(r'^\d+\.', line) and not m.group(1):
            continue
        n += 1
        pid = m.group(1) or (('b' if named else 'p') + '%02d' % n)
        prompts.append({'id': pid, 'prompt': text, 'named': named or pid.startswith('b')})
    return prompts


def extract_urls(text):
    out, seen = [], set()
    for u in URL_RE.findall(text or ''):
        u = u.rstrip('.,;:')
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def ask_one(prompt, plan, timeout=180):
    work = tempfile.mkdtemp(prefix='produkto-ask-')
    env = os.environ.copy()
    env['CLAUDE_CODE_DISABLE_AUTO_MEMORY'] = '1'
    env.pop('CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD', None)
    cmd = list(plan['cmd_prefix']) + [
        ASK % prompt,
        '--allowedTools', 'WebSearch,WebFetch',
        '--output-format', 'text',
    ]
    try:
        p = subprocess.run(cmd, cwd=work, env=env, capture_output=True, text=True, timeout=timeout)
        text = p.stdout if p.returncode == 0 else ''
        err = (p.stderr or '')[-800:]
        return {
            'ok': p.returncode == 0 and bool(text.strip()),
            'text': text,
            'error': None if p.returncode == 0 else (err or 'claude exited %s' % p.returncode),
            'returncode': p.returncode,
        }
    except subprocess.TimeoutExpired:
        return {'ok': False, 'text': '', 'error': 'timed out after %ss' % timeout, 'returncode': None}
    except OSError as e:
        return {'ok': False, 'text': '', 'error': str(e), 'returncode': None}
    finally:
        shutil.rmtree(work, ignore_errors=True)


def write_status(folder, status):
    with open(os.path.join(folder, 'collect-status.json'), 'w') as f:
        json.dump(status, f, indent=1, ensure_ascii=False)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('folder')
    ap.add_argument('--limit', type=int, default=16, help='max prompts to ask (default 16)')
    ap.add_argument('--concurrency', type=int, default=3)
    ap.add_argument('--samples', type=int, default=1, help='samples per prompt (default 1)')
    ap.add_argument('--timeout', type=int, default=180)
    args = ap.parse_args(argv)

    folder = args.folder
    os.makedirs(folder, exist_ok=True)
    plan = isolation_plan()
    prompts = parse_prompts(folder)[:max(args.limit, 0)]
    status = {
        'when': time.strftime('%Y-%m-%d %H:%M'),
        'isolation': plan['mode'],
        'reason': plan['reason'],
        'prompts_found': len(parse_prompts(folder)),
        'prompts_asked': 0,
        'answers_saved': 0,
        'failed': [],
        'simulated': False,
    }
    if not prompts:
        status['reason'] = 'No prompts.md or questions.md with numbered prompts was found.'
        write_status(folder, status)
        print(status['reason'])
        return 2
    if not plan['ok']:
        write_status(folder, status)
        print(plan['reason'])
        print('Wrote', os.path.join(folder, 'collect-status.json'))
        print('Keep the paste pack for Google, ChatGPT, and Claude. Do not invent answers.')
        return 3

    jobs = []
    for p in prompts:
        for sample in range(1, max(args.samples, 1) + 1):
            jobs.append((p, sample))

    answers_dir = os.path.join(folder, 'answers', 'claude')
    os.makedirs(answers_dir, exist_ok=True)
    rows = []

    def run(job):
        prompt, sample = job
        result = ask_one(prompt['prompt'], plan, timeout=args.timeout)
        return prompt, sample, result

    workers = max(1, min(args.concurrency, 4))
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futs = [pool.submit(run, job) for job in jobs]
        for fut in as_completed(futs):
            prompt, sample, result = fut.result()
            status['prompts_asked'] += 1
            fname = '%s.md' % prompt['id'] if args.samples == 1 else '%s-s%d.md' % (prompt['id'], sample)
            path = os.path.join(answers_dir, fname)
            if result['ok']:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(result['text'])
                    if not result['text'].endswith('\n'):
                        f.write('\n')
                status['answers_saved'] += 1
                rows.append({
                    'id': prompt['id'],
                    'question': prompt['prompt'],
                    'prompt': prompt['prompt'],
                    'engine': 'claude-isolated' if plan['mode'] == 'bare' else 'claude-isolated-partial',
                    'sample': sample,
                    'named_prompt': bool(prompt['named']),
                    'text': result['text'],
                    'cited': extract_urls(result['text']),
                    'source_file': os.path.relpath(path, folder),
                })
            else:
                status['failed'].append({'id': prompt['id'], 'sample': sample, 'error': result['error']})

    rows.sort(key=lambda r: (r['id'], r['sample']))
    jsonl = os.path.join(folder, 'answers.jsonl')
    existing = []
    if os.path.exists(jsonl):
        for line in open(jsonl, encoding='utf-8'):
            line = line.strip()
            if not line:
                continue
            row = json.loads(line)
            if row.get('engine') not in ('claude-isolated', 'claude-isolated-partial', 'claude-web'):
                existing.append(row)
    with open(jsonl, 'w', encoding='utf-8') as f:
        for row in existing + rows:
            f.write(json.dumps(row, ensure_ascii=False) + '\n')

    write_status(folder, status)
    print(plan['reason'])
    print('Saved %d of %d answers under %s' % (status['answers_saved'], len(jobs), answers_dir))
    if status['failed']:
        print('Failed: %d. See collect-status.json. Do not fill those gaps with simulated answers.' % len(status['failed']))
    print('Wrote', jsonl)
    return 0 if status['answers_saved'] else 4


if __name__ == '__main__':
    sys.exit(main())
