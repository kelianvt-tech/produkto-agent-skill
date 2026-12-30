# Repeat checks and the change log

## Why the method never changes
AI answers reshuffle from one run to the next. A trend only means something when each check asks the
same questions, in the same apps, with the same settings, the same number of times. Change any of those
and the comparison is broken; write it in `changes.md` and treat that check as a new baseline.

## Running a check
1. Copy `produkto/<domain>/questions.md` (or `prompts.md`) and `company.json` (older runs: `store.json`) into `results/checks/<date>/`. Don't edit the
   questions. New questions go at the bottom under a heading "Added <date>" and are compared only from
   the check they were added in.
2. Same apps as the baseline. Your own web search is labelled `claude-web`. For Google, ChatGPT
   (Temporary Chat, search on), and Claude, write a `paste-pack.md` with the same clean
   settings as before (private window, logged out or memory off, the same country) and let the owner
   paste answers into `answers/<app>.md`.
3. Runs: twice per question for the questions that matter most to sales, once for the rest, the same as
   last time. Record answers in `answers.jsonl` in produkto-agent's format, `engine` set per app, one line
   per run.
4. Score: `python3 ../produkto-agent/scripts/score.py produkto/<domain>/results/checks/<date>` (path from
   this skill's folder). It writes `score.md` in the check folder.
5. For Google, "no AI answer shown" is a result of its own, not a miss.

## Comparing (compare.md)
- Totals: named in X of Y answers now vs before, as counts. With fewer than about 30 answers per app,
  don't turn the difference into a percentage.
- Per question: named before / named now, position before / now, who was named first, and whether the
  cited pages changed (new sites, the brand's own page newly cited, a list the brand was pitched to).
- A move counts only when it shows in two checks in a row. One check up and the next down is noise.
- Next to every move, the change log entries that touched that question, written as a pattern ("named on
  this question after the listing on <site> went live on <date>"), never as a cause.
- Questions where nothing moved for two months: say so plainly; that is useful too.

## Timing
Monthly, on roughly the same day. An extra check 2-4 weeks after a large change for the apps that search
the web live. Answers that come from model memory (no links shown) move only when models are retrained,
on no published schedule: report them apart.

## changes.md format
```
# Change log: <brand>

| Date live | What changed | Pages / listings | Buyer questions it targets | Expected result and where it shows | Review dates | Result |
|---|---|---|---|---|---|---|
| 2026-12-03 | Added shipping times to 4 product pages | /products/... | Q3, Q7 | answers stop saying "shipping unknown"; Q3 named more often | 17 Dec, 14 Jan | too early |
```
- One line per change, written the day it goes live, before the results are in.
- Include tracking and method changes (a new channel rule, a new question, a different app).
- Result is one of: moved, didn't move, mixed, too early, can't measure, with the evidence in a few words.
- When two changes land in the same week on the same questions, say the result can't be split between
  them.
