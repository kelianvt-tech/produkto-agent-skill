---
name: produkto-content-plan
description: Decide what the brand should write or fix next on its own site, from evidence. Works with free data (Search Console, Bing, Google suggestions), and uses DataForSEO for real search numbers if the brand has an account. Lists every page, scores opportunities from Search Console and the buyer questions, maps the sub-questions AI looks up behind each buyer question, groups searches into pages by the results they share, finds pages competing with each other, checks the page type matches what ranks, then writes one brief per chosen page for produkto-writer. Use when someone asks "what should we write next", "content plan", "keyword research for our site", "which searches are we close on", "are two of our pages competing", "what does AI look up behind this question", "blog post or landing page?", "should we build pages at scale", or "just write the brief".
---

# Produkto content plan

Answers one question for a brand: what should we write or fix next on our own site, and why. It works
from what the brand already has (its pages, its Search Console data, its buyer questions) before
inventing anything new, and it ends with a brief a writer can follow and a checker can fail.

Page work here means making sure the brand's pages state the facts AI and searchers need. It is not
what gets a brand recommended. Lists, reviews, videos and threads usually matter more, and this skill
sends those questions to the skills that handle them.

## When to use it, and when not

Use it to plan content, check coverage, sort out overlapping pages, pick the right page type, or brief
one page. Run all of it, or one stage (see "Stages").

Not for:
- Writing the page itself: **produkto-writer** (it writes from the brief this skill produces).
- Improving one existing page line by line, low-click titles, internal links: **produkto-page-review**.
- Getting onto "best X" lists and comparison pages: **produkto-lists**. Review sites: **produkto-reviews**.
  Reddit, Quora, forums: **produkto-community**. Videos: **produkto-youtube**.
- Crawling, indexing, duplicate addresses, sitemaps: **produkto-site-health**.
- Product feeds, filter and variant pages: **produkto-shopping**. Language and country versions:
  **produkto-international**. What changed in traffic: **produkto-results**.
- No buyer questions yet and no idea where the brand stands in AI: run **produkto-agent** first.

## What you need

- **Required:** the site address, what the brand sells and to whom, the main country and language.
- **Helpful:**
  - A Google Search Console Performance export (free): the last 3 months, compared with the 3 before.
  - Bing Webmaster Tools (free): its Keyword Research tool for search demand, and its AI Performance
    report if the site has it.
  - GA4 conversions by landing page, the brand's facts and claims it must not make, competitors it
    already knows.
  - Files from produkto-agent in `produkto/<domain>/`: `company.json` (older runs: `store.json`),
    `questions.md` or `prompts.md`, `answers.jsonl`, `score.md`, `site-check.md`. Reuse them; don't redo that work.
- **With no access to anything:** read the sitemap and public pages with your web tools, search Google
  yourself, use autocomplete and "People also ask", and write buyer questions from the brand's own pages.
  Mark every number you couldn't measure as "not checked". Say up front that the plan is lower confidence.

How to pull each free source: `references/free-data.md`. With a DataForSEO account, real numbers replace
the estimates (section "With DataForSEO" below); nothing here needs it.

## Ground rules

1. **Evidence before ideas.** A search the brand already shows up for beats a bigger one it doesn't.
   Never pick a topic from search volume alone.
2. **Check what exists before planning anything new.** Every new page is checked against the inventory.
   A close existing page gets improved, not duplicated.
3. **One page per intent** (intent: what the searcher is trying to get done). Searches that Google
   answers with the same pages share one page, however different they sound.
4. **Off-site first.** A question Google and AI answer from review sites, lists and forums is sent to the
   off-site skills, not turned into a page.
5. **No thin pages at scale.** Google's spam policies cover many pages made mainly to rank, however they
   are made. A page per synonym, city or segment is how a site ends up there.
6. **Never invent facts, numbers or rankings.** Brand facts come from its pages or the owner; a missing
   one is written `[ask: ...]`. Unknown volume, difficulty or position is "not checked".
7. **Files only.** You write plans and briefs. You never publish, edit the live site, set redirects or
   change the CMS. The owner does that.
8. **Label every piece of evidence:** `measured` (Search Console, Bing, GA4), `observed` (you saw it on a
   results page or in an AI answer), or `guessed` (your reasoning). Add high / medium / low confidence.
9. Plain words, no em dashes, no promises about rankings or recommendations.

## Stages

Run in order for a full plan. Each stage can run alone; when it needs an earlier stage's file and that
file is missing, do a short version of that stage first and say so.

| Stage | Answers | File |
|---|---|---|
| 1. Inventory | What pages exist, what each is for | `inventory.csv`, `inventory.md` |
| 2. Opportunities | What's worth doing, scored | `opportunities.md` |
| 3. Sub-questions | What AI looks up behind a buyer question, and which page answers it | `sub-questions.md` |
| 4. Page map | Which searches share a page, hubs and supporting pages | `page-map.md` |
| 5. Competing pages | Which of the brand's pages fight over one search | `competing-pages.md` |
| 6. Page type | Does Google rank pages like this for that search | `page-type.md` |
| 7. Template pages | Should we build many pages from data at all | `template-pages.md` (only when asked) |
| 8. Briefs | Exactly what to write, for produkto-writer | `briefs/<slug>.md` |

"Just the brief": ask which page and which search, then run stage 6 for that search and a quick
inventory check (does a page already serve it?) before writing the brief.

Output goes in `produkto/<domain>/content-plan/` in the current directory. Create it.

## Steps

### Stage 1: inventory
1. Collect every page address. Start with `/sitemap.xml`; if it's missing, `/robots.txt` usually names
   the sitemap. The navigation or a list the owner pastes also works. Strip tracking tags, drop admin, search, cart, account and test pages.
2. Sort pages into sections: home, product or service, category, landing, comparison, guide or blog,
   help, pricing, about and policies.
3. For the pages that matter (money pages, top guides, anything in Search Console), read the page and
   fill the columns in `references/inventory-columns.md`. Leave unknowns blank; never guess.
4. Attach Search Console numbers per page with the date range. Flag: no clear purpose, stale facts or
   years, no path to buying or contacting, two pages doing one job, a blog post where a landing page is
   needed.
5. **If the brand sells products online:** list category and product pages too (from `company.json` or `store.json` if
   present). Category pages are usually the hubs for product searches.

### Stage 2: opportunities
1. Write down the business context in a few lines: what it sells, who buys, how they convert, brand
   searches, topics to avoid.
2. Mine Search Console (`references/free-data.md` has the filters): searches at positions 11 to 30,
   pages shown often but rarely clicked, longer searches the site already appears for, pages that
   convert but get little search traffic.
3. Add new ideas from the buyer questions, Bing Keyword Research, autocomplete and "People also ask".
   Check each against the inventory: if a page already ranks 1 to 10, it's "defend", not "new".
4. Read the top 5 results for every idea worth keeping before you recommend content (what kind of pages
   win, what they cover, what's missing). A search full of forums, marketplaces or lists is off-site.
5. Give each one type and a score, following `references/opportunity-scoring.md`, and one action:
   improve, new page, landing page, comparison page, merge, link, send off-site, or skip.
6. Remove repeats: anything already planned or done (check older files in this folder) stays out
   unless something material changed.

### Stage 3: sub-questions
1. Take 3 to 10 buyer questions (from `questions.md`, `score.md` winnable ones first, or the owner).
2. For each, list 10 to 20 short searches an engine might run to build the answer. Types, sources and
   labels are in `references/sub-questions.md`. Google says its AI features may run several related
   searches, and OpenAI describes ChatGPT search turning a prompt into searches of its own; neither
   publishes them, so your list is `guessed` unless you saw the searches.
3. Map each one to the page and heading that answers it, with a status (answered, weak, hidden, wrong
   page, on two pages, missing, answered by other sites).
4. Decide per sub-question: add a section to an existing page (the default), add a page (only when the
   strict test in the reference passes), send off-site, or leave it. At most 3 new pages per buyer
   question per round.

### Stage 4: page map
1. For each search worth keeping, read the top 10 normal results (no ads, no AI box, no video rows) in
   the right country and language, within the same few days.
2. Group searches into pages by shared results, not by wording, using the rule in
   `references/page-map.md`. Then group pages into clusters: one broad hub, narrower supporting pages.
3. Match each page to the inventory: create, improve, merge (to stage 5), retarget (to stage 6), or leave.
4. Write the link pattern per cluster (hub to each supporting page and back). Turning it into exact
   sentences on live pages is **produkto-page-review**'s job.

### Stage 5: competing pages
Follow `references/competing-pages.md`. You need Search Console with each search and page on the same
row (the reference shows the free way to get it). A real conflict needs the same search, the same
intent, two or more of the brand's pages with real impressions, and a cost. Then pick one decision per
conflict (keep both, merge, split the jobs, mark the main copy, or take the words off the wrong page)
and write the change list as a draft.

### Stage 6: page type
The full reading guide, with our bars and what each results-page box means, is in
`references/page-type.md`.
1. For the main search, read the top 10 results and list each one's page type, angle, depth and date,
   plus the boxes Google adds (AI Overview, "People also ask", shopping rows, videos, forums, maps).
2. Name the pattern: a type shared by most of the top 10 is the one to match; no clear winner means
   the search has several meanings, so pick the one the brand serves best.
3. Read the brand's page the same way, including what fits on a phone screen without scrolling and what
   the page asks the reader to do next (buy, book, compare, contact).
4. Verdict: **fits**, **partly fits** (right type, wrong angle, depth, freshness or next click), or
   **wrong type** (edits won't fix it; name the page that's needed and what happens to the current one).
   Edits to an existing page go to **produkto-page-review**; a new page goes to stage 8.
5. If you can't see the results (a bot check, nothing loads), don't rebuild them from memory or try to
   get around the check. Ask the owner for a screenshot of the first page.

### Stage 7: template pages (only when asked, or when someone proposes many pages)
Run the strict check in `references/template-pages.md`. Default answer for most brands is "don't":
a few hand-written pages or one good hub usually serve better. Only a small test is ever planned here.

### Stage 8: briefs
1. One brief per chosen page, highest priority first, at most 5 per run.
2. Decide new page or improve existing before anything else. For a page that already ranks, keep its
   title unless the evidence justifies the risk, and say the risk.
3. Fill `references/brief-template.md` completely. Every heading in the outline must be specific to this
   search; a heading that could sit in any article gets rewritten.
4. Facts come from the brand's pages, each with the page it came from. Missing ones are `[ask: ...]`.

## With DataForSEO (optional, paid)

The owner pays DataForSEO per call, so follow the cost rules in `../produkto-agent/references/dataforseo.md` first (say the cost, wait for a
yes, log every call). Use the helper `../produkto-agent/scripts/dfs.py`.
- **Real search numbers:** Google search volume and difficulty for each candidate phrase, related searches
  that keep the phrase's meaning, and AI search volume for question-shaped phrases. Write the number and
  the date next to each opportunity instead of high / medium / low.
- **The top 10 per search**, to group searches into pages by shared results and to check page type.
- **What the site already ranks for**, as a second source next to Search Console (small sites often have
  no data there).
- **Questions where competitors get named**, from the mentions database, as extra candidates.

## What you hand back

In `produkto/<domain>/content-plan/`:
- `CONTENT-PLAN.md`: 3 lines on top (Found, Biggest gap, First move), then one
  ranked list mixing every stage: off-site routes first, then fixes to existing pages, then new pages.
  Each line: action, why (evidence with its label), file, priority (do first / do next / later / skip).
  Then "Not doing and why", "What I couldn't check", and **Next** (below).
- The stage files that ran, each opening with the same 3 lines.
- `briefs/<slug>.md`, one per page.

**Next** names the skill for each follow-up: produkto-writer for every brief, produkto-page-review for
edits and internal links, produkto-lists / produkto-reviews / produkto-community / produkto-youtube for
off-site sub-questions, produkto-site-health if pages aren't indexed, produkto-results to re-check later.

## Stop and ask the owner if

- A plan or brief needs a fact, price, claim or comparison the brand's pages don't state.
- A merge or redirect would remove a page with more links, sales or ad and email traffic than the one
  kept, or a page used in campaigns.
- Search Console has no search-and-page pairing, or under 4 weeks of data, for a competing-pages check.
- The money page itself isn't indexed or doesn't show up anywhere: send to produkto-site-health first.
- Someone asks for one page per city, segment or keyword variant: run stage 7 and say no plainly if it
  fails.
- The results you'd base a verdict on look personalised, from the wrong country, or you couldn't see them.
