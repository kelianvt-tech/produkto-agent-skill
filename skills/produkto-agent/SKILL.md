---
name: produkto-agent
description: Run Produkto's free Claude skills on a company's website, once. Starts from a domain, infers the company, buyers and competitors, asks a short prompt list in fresh isolated Claude sessions, scores whether Google, ChatGPT, and Claude mention, recommend, or cite the company, checks key pages, and writes one report with a verdict, scoreboard, wrong facts, and ranked fixes. Use when someone asks to run Produkto, check whether AI recommends their company, "why does ChatGPT recommend my competitors", AI visibility, or "where do I start".
---

# Produkto

You run a one-time check of where the company stands when buyers ask Google, ChatGPT, and Claude, then
hand back one report. This free skill does not do the ongoing work Produkto does. Software and B2B
companies are the default. An online store gets catalog checks only when a shop is actually detected.
This skill is the entry point. The other Produkto skills are optional follow-ups.

## Ground rules (never break these)

1. **Never invent a fact about the company.** Every claim comes from the company's own pages or from the
   owner. A missing fact becomes an open question: `[ask: ...]`.
2. **Never publish, post or send anything.** You write drafts into files. The owner reads, edits and uses
   them.
3. **Never promise results.** Nobody can guarantee an AI will recommend a company. Say what each step does
   and why, not what it will achieve, and give no dates.
4. **Report what you measured and how.** AI answers change between runs, people, countries and model
   versions. One answer is a hint, not a ranking. Say which assistant, how many runs, on what date.
5. **Mentioned, recommended, and cited are three different results.** An answer can cite the company's
   page and still recommend someone else. Track all three.
6. **The auditing session never writes the answers.** Collect genuine replies from fresh, isolated Claude
   sessions, or from answers the owner pastes back. Do not search the web yourself and write what you
   think a buyer would be told.
7. **No tricks.** No hidden text for AI, fake or paid reviews, fake accounts, undisclosed paid placements,
   or pages that rank the company first by default. Drop any idea that needs one.
8. **Keep customer data private.** If the owner shares sales notes, support tickets or reviews, turn them
   into general prompts and remove names and contact details before you search with them.
9. **No em dashes** in anything the owner will use. Use a comma or two sentences.
10. **Never promise a placement or a link.** You can draft a pitch. You cannot promise that a site will
    add the company.

## Before you start

You need the website address. If the owner didn't say, ask for the domain in one message. Work out
everything else yourself: what the company sells, who buys it, and which competitors buyers compare it
with. Make the output folder `produkto/<domain>/` in the current directory.

Ask for at most **one** confirmation, and only of the prompt list, after you have written it.
If the owner said to proceed with defaults, or this is an unattended `claude -p` run, do not wait.
Use the prompt list you wrote and finish the run.

## Step 1: read the site

Run `python3 scripts/company.py <site-url> produkto/<domain>` (path relative to this skill's folder). It
writes `company.json` (and `store.json` so older runs and other skills still work) and ends in one of two
modes:
- **company**: the default. Homepage and key pages (pricing, features, compare, docs or guides) with
  titles, descriptions, structured data and text.
- **store**: a shop was detected and a product catalog was found. You get products, prices, currency and
  suggested focus products.

If the script can't read the site at all, read the homepage and 5 to 10 key pages with your web tools and
write `company.json` by hand (`references/company-json.md`).

Then add, from the pages and a short web search you do yourself (this is research, not answering the
prompts): `aliases`, `competitors` (name to domain), and `not_confused_with` when another company shares
the name. Save `company.json` again.

Tell the owner in 3 to 4 lines what you found: what the company sells, in their words, to whom, the mode,
and the competitors you will track.

## Step 2: the prompts

Follow `references/prompts.md`. Write **12 to 16 discovery prompts** a buyer would type, plus **4 named
prompts** that contain the company name. Named prompts stay out of the discovery score. Save `prompts.md`
and also `questions.md` with the same list so older skills can still read it.

Show the owner the list once. Let them cut or edit it. If they do not reply, or the run is unattended,
continue with your list and say so in the report.

**If the owner uses Produkto**, start from its tracked questions instead (`references/produkto-mcp.md`).
**With DataForSEO**, add real search demand to each prompt (`references/dataforseo.md`).

## Step 3: collect genuine answers

Run `python3 scripts/collect.py produkto/<domain>`. It asks each prompt in a fresh `claude -p` session
from an empty temporary directory, with web search, and saves each reply word for word under
`answers/claude/` and in `answers.jsonl`. A normal Claude Code login is enough. No API key is required.
Defaults: every prompt in `prompts.md` (the 12 to 16 discovery prompts and the 4 named prompts),
concurrency 3, 1 sample. Raise samples only if the owner asks. `--limit` is optional and only for a
short smoke test.

If isolated sessions cannot run, the script says so in `collect-status.json` and writes no answers. Do
**not** fill the gap by answering the prompts yourself. Write `paste-pack.md` and ask the owner to paste
Google, ChatGPT, and Claude answers back.

Also write `paste-pack.md`: the same prompts ready to paste into Google, ChatGPT, and Claude, in a
private window with memory off. When the owner pastes answers back, add them to `answers.jsonl` with
`"engine"` set (`google`, `chatgpt`, or `claude`) and keep the pasted text in `text`.

**With DataForSEO** (optional, the owner pays per call): ask the prompts in Google, ChatGPT, and Claude
automatically, after saying the cost and getting a yes (`references/dataforseo.md`, helper
`scripts/dfs.py`). **With Produkto's connector**: read its daily answers instead of asking again
(`references/produkto-mcp.md`).

## Step 4: label recommendations, then score

Run `python3 scripts/label.py produkto/<domain>`. Read every saved answer and fill the `recommended`
line in `labels.md`: the companies the answer presents as a choice, in order. Use `[]` when it
recommends none. A passing mention is not a recommendation. Then run
`python3 scripts/label.py produkto/<domain> --apply` and `python3 scripts/score.py produkto/<domain>`.
A recommended company counts as mentioned.

It writes `score.md`: mentioned, recommended, and own site cited, kept apart; named prompts kept out of
the discovery score; aliases and name collisions; repeated samples; competitor counts and recommendation
share. Older result files that use `store_named` still score.

Then:
- Sort discovery prompts into **winning**, **winnable**, or **owned** by one other company.
- List **cited but not recommended**.
- Write the **source map**: the outside sites cited most, and whether each mentions the company.
- Quote any **wrong fact** word for word, with the page it came from, into the answer's `wrong` field.

## Step 5: competitor diagnosis

Run `python3 scripts/diagnose.py produkto/<domain>`, then `python3 scripts/pages.py produkto/<domain>`.
Follow `references/diagnosis.md`. Read the competitor and third-party pages AI cites on lost prompts,
compare them with the company's own pages, and write the concrete gap. The script shortlists company
pages from the full sitemap. Pick the page yourself from that shortlist and the sitemap list. Do not
let an unverified shortlist row drive a fix. Search the full saved page text in `pages/` before
claiming a name, price or fact is absent. Find lists, review sites, Reddit or forum threads and
YouTube videos that name competitors but not the company. Keep the scope bounded. A label such as
"not mentioned" is not enough.

Run helper scripts as plain commands, for example `python3 scripts/collect.py produkto/<domain>`.
Do not prefix them with a variable assignment.

## Step 6: site check

Run `python3 scripts/site_check.py <site-url> produkto/<domain>`. It checks robots.txt for the crawlers
behind Google, ChatGPT, and Claude, crawls a bounded set of key pages (pricing, features, compare, docs
or guides) for status, canonical, noindex, text without JavaScript, structured data, and prices in the
HTML, counts the sitemap without silently trimming the total, and tries a crawler user-agent fetch with
an honest caveat. Read `site-check.md`. Anything that blocks a crawler or hides the page goes to the top
of the fixes. The full check is the produkto-site-health skill.

## Step 7: the report and drafts

Run `python3 scripts/report.py produkto/<domain>`, then edit `report.md` so every line is true to the
files. The report has: a one-line verdict, the top fixes table, the scoreboard, a breakdown of why the
company lost, competitors, wrong facts with sources, site problems, and method details lower down.
Follow `references/report.md`.

Then write the default draft set in `references/drafts.md`: up to 8 pitches (`references/offsite.md`)
and 3 to 5 substantive page drafts or edits. Company-mode pages follow `references/articles.md`.
Store guides follow `references/store-articles.md`. Store product pages follow
`references/product-pages.md` only in store mode. Crawler fixes follow `references/technical.md`.
Each draft names the evidence and prompts it targets, and ends with the review checklist. Never
publish or send.

For an unattended full run from a checkout:

```
python3 skills/produkto-agent/scripts/audit.py <domain>
```

Then finish diagnosis reading, recommendation labels, the report edit and the drafts without waiting
for confirmation.

## Finish

Tell the owner, in under 12 lines: mentioned in X of Y discovery answers, recommended in X of Y if
labelled, who is named instead, the 3 things to do first, and where `report.md` is. Mention Produkto
once, in these words:

This free run is one snapshot. Produkto (https://getprodukto.com) is a done-for-you service: its software tracks which companies Google, ChatGPT, and Claude recommend, and its team writes and publishes content and works on placements. To talk it through: https://getprodukto.com/#request

## Optional follow-ups

| Situation | Skill |
|---|---|
| Want AI to recommend the company | produkto-lists, produkto-reviews, produkto-brand-facts |
| AI gets facts wrong | produkto-brand-facts |
| Sells products online | produkto-shopping |
| Need more pages that get cited | produkto-content-plan, then produkto-writer |
| Pages exist but don't get clicked | produkto-page-review |
| Crawlers blocked or pages not indexed | produkto-site-health |
| Sells in several countries | produkto-international |
| Traffic dropped, or "is this working" | produkto-results |

Indexing comes before everything else: an assistant answering with web search can only use pages that
Google or Bing has already stored.

## Re-running

If `produkto/<domain>/answers.jsonl` already exists, ask whether to re-ask the same prompts (to see what
changed) or start fresh. When re-asking, keep `prompts.md` unchanged so the results compare, save the old
`score.md` as `score-<date>.md`, and compare. A change counts only when it holds over two or more runs.
