#!/usr/bin/env python3
"""Collect genuine Claude answers for the prompts in a run folder.

    python3 collect.py <folder> [--limit N] [--concurrency 3] [--samples 1]

By default every prompt in prompts.md is asked, including the named prompts.

Each prompt is asked in a fresh `claude -p` process, started from an empty temporary
directory. A normal Claude Code subscription login is enough: no API key is required.
Isolation uses `--safe-mode` when the CLI has it, which keeps login while leaving out
CLAUDE.md, memory, plugins and MCP servers. `--bare` is used only when an API key is
set, because bare mode does not read a subscription login. Replies are saved word for
word. This script never writes an answer itself. If isolated sessions cannot run, it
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
NESTED_ENV = (
    'CLAUDECODE',
    'CLAUDE_CODE_ENTRYPOINT',
    'CLAUDE_CODE_SESSION_ID',
    'CLAUDE_CODE_PARENT_SESSION_ID',
)


def which_claude():
    found = shutil.which('claude')
    if found:
        return found
    for cand in (os.path.expanduser('~/.local/bin/claude'), '/usr/local/bin/claude'):
        if os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand
    return None


def claude_help(exe=None):
    exe = exe or which_claude()
    if not exe:
        return ''
    try:
        p = subprocess.run([exe, '--help'], capture_output=True, text=True, timeout=20,
                           stdin=subprocess.DEVNULL)
        return (p.stdout or '') + (p.stderr or '')
    except (OSError, subprocess.TimeoutExpired):
        return ''


def has_flag(help_text, flag):
    return flag in (help_text or '')


def isolation_plan(help_text=None, exe=None):
    """Decide how isolated a claude -p run can be on this machine.

    Prefer --safe-mode for a logged-in Claude Code install. --bare skips more
    local context, but it never reads a subscription login, so it is only used
    when ANTHROPIC_API_KEY is set and --safe-mode is missing.
    """
    exe = exe or which_claude()
    help_text = claude_help(exe) if help_text is None else help_text
    if not exe:
        return {
            'ok': False,
            'mode': 'unavailable',
            'reason': 'The claude command is not on PATH, so isolated Claude sessions cannot run here.',
            'cmd_prefix': None,
            'flags': [],
        }
    flags = []
    if has_flag(help_text, '--safe-mode'):
        flags.append('--safe-mode')
        mode = 'safe-mode'
        reason = ('Using claude --safe-mode -p from an empty temporary directory. '
                  'A normal Claude Code login is enough. CLAUDE.md, memory, plugins and MCP servers stay out.')
    elif has_flag(help_text, '--bare') and os.environ.get('ANTHROPIC_API_KEY'):
        flags.append('--bare')
        mode = 'bare'
        reason = 'Using claude --bare -p from an empty temporary directory, with web search allowed.'
    else:
        mode = 'temp-dir'
        reason = ('This Claude CLI has no --safe-mode. Sessions start from an empty temporary directory, '
                  'with MCP servers and slash commands turned off when those flags exist. '
                  'User-level instructions may still load. Label the answers as possibly contaminated.')
    for flag in ('--strict-mcp-config', '--disable-slash-commands', '--no-session-persistence'):
        if has_flag(help_text, flag):
            flags.append(flag)
    return {
        'ok': True,
        'mode': mode,
        'reason': reason,
        'cmd_prefix': [exe] + flags + ['-p'],
        'flags': flags,
        'help': help_text,
    }


def child_env():
    env = os.environ.copy()
    env['CLAUDE_CODE_DISABLE_AUTO_MEMORY'] = '1'
    env.pop('CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD', None)
    for key in NESTED_ENV:
        env.pop(key, None)
    return env


def build_cmd(plan, prompt):
    help_text = plan.get('help') or ''
    cmd = list(plan['cmd_prefix']) + [ASK % prompt]
    if has_flag(help_text, '--tools'):
        cmd += ['--tools', 'WebSearch,WebFetch']
    if has_flag(help_text, '--allowedTools') or has_flag(help_text, '--allowed-tools'):
        cmd += ['--allowedTools', 'WebSearch,WebFetch']
    if has_flag(help_text, '--permission-prompts'):
        cmd += ['--permission-prompts', 'none']
    if has_flag(help_text, '--output-format'):
        cmd += ['--output-format', 'text']
    return cmd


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


def combined_output(stdout, stderr):
    parts = [p.strip() for p in (stdout or '', stderr or '') if p and p.strip()]
    return '\n'.join(parts)


def ask_one(prompt, plan, timeout=180):
    work = tempfile.mkdtemp(prefix='produkto-ask-')
    cmd = build_cmd(plan, prompt)
    try:
        p = subprocess.run(
            cmd, cwd=work, env=child_env(), stdin=subprocess.DEVNULL,
            capture_output=True, text=True, timeout=timeout)
        out = p.stdout or ''
        err = p.stderr or ''
        text = out if p.returncode == 0 and out.strip() else ''
        error = None
        if p.returncode != 0 or not out.strip():
            error = combined_output(out, err)[-1200:] or 'claude exited %s' % p.returncode
        return {
            'ok': p.returncode == 0 and bool(out.strip()),
            'text': text,
            'error': error,
            'returncode': p.returncode,
            'cmd': cmd,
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


def engine_name(mode):
    if mode in ('safe-mode', 'bare'):
        return 'claude-isolated'
    return 'claude-isolated-partial'


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('folder')
    ap.add_argument('--limit', type=int, default=0,
                    help='max prompts to ask (default 0: every prompt in the file)')
    ap.add_argument('--concurrency', type=int, default=3)
    ap.add_argument('--samples', type=int, default=1, help='samples per prompt (default 1)')
    ap.add_argument('--timeout', type=int, default=180)
    args = ap.parse_args(argv)

    folder = args.folder
    os.makedirs(folder, exist_ok=True)
    plan = isolation_plan()
    found = parse_prompts(folder)
    prompts = found[:args.limit] if args.limit and args.limit > 0 else found
    status = {
        'when': time.strftime('%Y-%m-%d %H:%M'),
        'isolation': plan['mode'],
        'reason': plan['reason'],
        'flags': plan.get('flags') or [],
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
                    'engine': engine_name(plan['mode']),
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
        for item in status['failed'][:5]:
            print('  %s: %s' % (item['id'], item['error']))
    print('Wrote', jsonl)
    return 0 if status['answers_saved'] else 4


if __name__ == '__main__':
    sys.exit(main())
