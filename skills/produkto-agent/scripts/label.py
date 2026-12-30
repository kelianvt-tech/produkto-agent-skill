#!/usr/bin/env python3
"""Prepare and apply recommendation labels for saved answers.

    python3 label.py <folder>
    python3 label.py <folder> --apply

The first form writes labels.md: each answer, the companies detected in the text,
and a blank recommended line. A reader fills recommended with the companies the
answer presents as a choice, in order, or [] for none. --apply writes those lists
back into answers.jsonl. A recommended company is treated as mentioned.
Standard library only.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from company import load_company  # noqa: E402
from score import names_of, competitor_map, mentioned_in, load_rows, prompt_text  # noqa: E402


def detected(text, profile):
    company, names, _ = names_of(profile)
    found = []
    if mentioned_in(text, names)[0]:
        found.append(company or names[0])
    for rival, meta in competitor_map(profile).items():
        if mentioned_in(text, [rival] + list(meta.get('aliases') or []))[0]:
            found.append(rival)
    return found


def write_sheet(folder):
    profile = load_company(folder)
    rows = load_rows(folder)
    lines = ['# Answer labels', '',
             'Fill `recommended:` with the companies the answer presents as a choice, in order.',
             'Use `[]` when it recommends none. A passing mention is not a recommendation.',
             'Then run `python3 scripts/label.py <folder> --apply`.', '']
    for r in rows:
        pid = r.get('id') or 'answer'
        lines.append('## %s' % pid)
        lines.append('prompt: %s' % prompt_text(r))
        lines.append('mentioned: %s' % (', '.join(detected(r.get('text') or '', profile)) or 'none detected'))
        rec = r.get('recommended')
        if isinstance(rec, list):
            lines.append('recommended: %s' % (', '.join(rec) if rec else '[]'))
        else:
            lines.append('recommended:')
        lines.append('')
    open(os.path.join(folder, 'labels.md'), 'w').write('\n'.join(lines) + '\n')
    print('Wrote', os.path.join(folder, 'labels.md'))


def apply_sheet(folder):
    path = os.path.join(folder, 'labels.md')
    if not os.path.exists(path):
        sys.exit('No labels.md. Run python3 scripts/label.py <folder> first.')
    labels = {}
    current = None
    for raw in open(path, encoding='utf-8'):
        line = raw.strip()
        if line.startswith('## '):
            current = line[3:].strip()
        elif current and line.lower().startswith('recommended:'):
            value = line.split(':', 1)[1].strip()
            if value == '':
                continue
            if value == '[]':
                labels[current] = []
            else:
                labels[current] = [p.strip() for p in value.split(',') if p.strip()]
    rows = load_rows(folder)
    changed = 0
    for r in rows:
        pid = r.get('id')
        if pid in labels:
            r['recommended'] = labels[pid]
            if any(mentioned_in(x, names_of(load_company(folder))[1])[0] for x in labels[pid]):
                r['company_named'] = True
            changed += 1
    with open(os.path.join(folder, 'answers.jsonl'), 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    print('Applied %d recommendation lists to answers.jsonl' % changed)


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    folder = sys.argv[1]
    if len(sys.argv) == 3 and sys.argv[2] == '--apply':
        apply_sheet(folder)
    else:
        write_sheet(folder)


if __name__ == '__main__':
    main()
