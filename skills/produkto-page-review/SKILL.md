---
name: produkto-page-review
description: Improve pages a brand already has. Reviews one page against the search it should win and hands back exact before/after edits, reviews a landing page for the buyer and for Google and AI with a scorecard, finds pages Google shows but people rarely click and writes title and description options with a test plan, and lists the internal links to add, plus pages nothing links to. Use when someone asks "review this page", "why isn't this page ranking", "audit my landing page", "is this page ready for AI search", "low click-through rate", "rewrite my title tags", "which pages should link here" or "find orphan pages".
---

# Produkto page review

This skill works on pages that already exist. It does four jobs, alone or together:

- **A. One page, one search:** compare a page with what ranks for its search today, then write exact edits.
- **B. Landing page:** check each section twice, once for the buyer and once for Google and AI, and score it.
- **C. Low clicks:** find pages Google shows often but people skip, and write better titles and descriptions.
- **D. Internal links:** map how the site's pages link to each other and list the links to add or fix.

A page edit makes sure the page states clearly the facts a buyer, Google and AI need. It doesn't, on its
own, get a brand recommended: the lists, reviews, videos and threads AI reads usually matter more. Say this
once in the output, and keep the off-site work from `PLAN.md` ahead of page edits.

## When to use it, and when not

Use it for a page that exists and isn't doing its job: it ranks low, gets visits but no sign-ups or sales,
gets shown but not clicked, or nothing links to it.

Use another Produkto skill instead when:
- the page is a different type from the pages that win its search (a product page where lists win), or
  two of the brand's pages fight for one search: **produkto-content-plan**;
- the page or section doesn't exist yet, or needs writing from scratch: **produkto-writer**;
- the whole site has crawling, indexing, speed or sitemap problems: **produkto-site-health**;
- AI repeats wrong facts about the brand that come from other sites: **produkto-brand-facts**;
- product markup, feeds, filter pages or image work in depth: **produkto-shopping**;
- getting onto the outside pages AI cites: **produkto-lists**, **produkto-reviews**, **produkto-youtube**,
  **produkto-community**;
- measuring what changed after edits ship: **produkto-results**.

## What you need

**Required**
- The site address, and for jobs A and B the page address (or its HTML if it isn't live yet).
- For job A: the one search the page should win, plus up to five close wordings. For job B: the owner's own one-line
  description of what they sell and to whom, and the page's one main action (buy, book a demo, start a
  trial, ask for a quote).
- The market: country and language.

**Helpful**
- Google Search Console (free): the Performance report for the last 3 months, filtered to the page, with
  its searches, clicks, impressions (times shown), click rate and average position. Job C needs the
  searches and pages together; job D uses the Links report.
- Bing Webmaster Tools, GA4 (visits and sign-ups or sales per page), PageSpeed Insights (real-visitor speed
  data), Google's Rich Results Test (markup).
- The brand's real prices, plan names, policies and voice, so edits use facts.

**With no access to anything:** everything still works from public pages. Read the page and its source
(`view-source:` or a plain fetch) for the title, description, canonical, robots tag, headings and markup.
Look the search up yourself in a private browser window with the market's country, or ask the owner for
screenshots.
For links, start from `/sitemap.xml` and read the pages. Anything you couldn't see is written
"not checked", never guessed. If the owner already uses a desktop crawler, its link export saves time on
job D; it isn't needed.

## Ground rules

1. **Exact edits only.** Every finding has the current text (or "missing"), the replacement text, and one
   plain reason tied to what you saw. "Improve content quality" or "add keywords" is not a finding.
2. **Never invent facts about the brand.** Prices, numbers, dates, claims and features come from the
   brand's pages or the owner. A missing one is written `[ask: current starting price]`.
3. **Indexing first.** If the page can't be indexed (blocked, noindex, canonical to another page, error,
   redirect), report that alone and stop the copy work until it's fixed.
4. **Compare with what ranks now**, in the right market, not a generic checklist. No word counts, no
   keyword density targets.
5. **Protect what works.** On a page in the top 3 for its search, changing the title, main heading,
   address or opening carries risk: say so and prefer adding over replacing.
6. **Use "Leave it" honestly.** A slightly long description or a skipped heading level rarely deserves
   anyone's afternoon.
7. **Files only.** You write drafts. You never edit the live site, the CMS, robots.txt or the store. The
   owner does that.
8. **No promises.** Say what an edit does and why, not what ranking or AI mention it will bring.
9. **No em dashes** in anything the owner will read. Explain each SEO term the first time you use it.

Priority labels used in every job: **Fix now** (Google or AI can't reach the page, or it says something false),
**Fix next** (costs visits, sign-ups or clear answers), **Worth doing**, **Leave it**. Each finding also
says how you know: **observed** (you looked yourself), **from a tool** (Search Console or a test),
**guessed** (from indirect signs), and how sure you are: sure, fairly sure or unsure.

## Steps

### 0. Set up
1. Make `produkto/<domain>/page-review/` in the current directory.
2. If the entry skill ran, read `produkto/<domain>/company.json` (older runs: `store.json`), `questions.md`, `answers.jsonl` and
   `site-check.md`. They tell you the brand's facts, its buyer questions, which pages AI cites, and any
   crawler blocks. If they're missing, read the homepage and about page yourself and say so in the output.
3. Ask which job(s) the owner wants if it isn't clear. A single page address usually means A (or B if it's
   a landing, product, service or pricing page). "Low clicks" means C. "Links" or "orphans" means D.

### 1. Job A: one page against its search
Follow `references/one-page.md`. In short:
1. Check the page can be indexed at all. Stop here if not.
2. Look at the top 5 results for the search: what kind of page wins (guide, list, product, comparison,
   tool), the angle, the format. If the brand's page is a different kind, that's the finding: hand off to
   produkto-content-plan.
3. Work through the title, the main heading and outline, the description, the first screen at phone width,
   the gaps against the ranking pages, dated facts, links in and out, images, markup, the address, speed
   and the call to action.
4. Write about 15 edits, ordered by priority, plus a short "Leave it" list.

### 2. Job B: landing page, two readers
Follow `references/landing-page.md`. In short:
1. Check it can be found (status, noindex, canonical, robots rules for Google, Bing and the AI search
   crawlers) and that the words are in the raw HTML, before any script runs.
2. Check the search snippet (title, description, address).
3. Score nine sections twice, person and machine: opening line, call to action, visual, what it does for
   the buyer, social proof, alternatives, price, objections, and who's behind it. Each gets Pass, Partial,
   Fail, Missing or Not needed.
4. Write `paste-pack.md` with four questions about the brand for Google, ChatGPT, and Claude, in a
   private window. Ask the owner to paste the answers back into `answers/<engine>.md`, then note what each
   gets wrong and which page it took it from.
5. Check speed, markup, mobile and the links pointing at the page. Write the scorecard and about 12 fixes.

### 3. Job C: pages shown but not clicked
Follow `references/low-clicks.md`. In short:
1. Export Search Console rows that pair a search with a page (Web, last 3 months).
2. Remove searches for the brand's own name, then build this site's click rate per position band.
3. Rank page-one pages by the clicks they fall short of that curve.
4. Check the live results before blaming the wording: an AI Overview, ads, product boxes or a different
   intent can explain it. Only pages where the wording is the problem get new options.
5. Note the title Google really prints, write three title and description options per page, and a 28-day
   test with an untouched comparison batch.

### 4. Job D: internal links
Follow `references/internal-links.md`. In short:
1. Agree the 5 to 20 pages that matter most to the business.
2. Build the list of links (source, target, anchor, body or menu), work out how many clicks each page is
   from the homepage, and find pages nothing links to (orphans) and pages buried four or more clicks deep.
3. Fix broken plumbing: links to errors, redirects, non-main addresses, nofollowed own pages, vague anchors.
4. For each important page, pick related source pages and write the exact sentence each new link sits in.
5. Check the plan against the limits (at most five new links per source page in one round, one link per
   target per page, no link to a page that isn't live and indexable).

**If the brand sells products online:** product and category (collection) pages are the pages that matter
most. In A and B also check the price with currency, availability, delivery and returns near the buy
button, and product markup that matches the visible page. In D check every product sits in at least one
collection, that guides link to the products they mention, and that filter pages don't swallow the links.
Hand deeper product markup, variant and image work to produkto-shopping.

## With DataForSEO (optional, paid)

The owner pays DataForSEO per call, so follow the cost rules in `../produkto-agent/references/dataforseo.md` first (say the cost, wait for a
yes, log every call). Use the helper `../produkto-agent/scripts/dfs.py`.
- **The current top 10** for the page's target search, in the right country, to compare with.
- **Search volume** for the page's main and second phrases, so title changes aim at what people type.

## What you hand back

All in `produkto/<domain>/page-review/`:
- `review-<page-slug>.md` (job A): summary lines, snapshot (indexable, canonical, search numbers, intent
  match, features on the results page, pages compared), numbered edits, sections to add, internal links to
  add, Leave it, not checked.
- `landing-<page-slug>.md` (job B): summary lines, can it be found, scorecard table, numbered fixes, what
  AI says about the brand (once answers are pasted back), Leave it, not checked.
- `low-clicks.md` (job C): the site's click-rate baseline, candidate pages with three options each, pages
  that aren't a snippet problem, the test plan, not checked.
- `internal-links.md` (job D): coverage, support for priority pages, links to add, links to fix, orphans
  and buried pages, hub pages, Leave it, not checked.
- `paste-pack.md` and `answers/` when AI questions are part of job B.

Every file opens with three lines (in short, biggest issue, start with) and ends with a
short **Next** section naming the Produkto skill to run next and why. Templates are in the reference files.

## Stop and ask the owner if

- There's no target search for job A and no Search Console data to pick one. Ask; a guessed search wastes
  the whole review.
- The owner's one-sentence description and the landing page disagree about what is sold or to whom. That is
  the finding; don't polish a page that sells the wrong thing.
- An edit needs a price, number, date or claim you don't have, or touches health, money or legal claims.
  Use `[ask: ...]` and say who must confirm.
- Search Console has too little data to build a click-rate baseline. Say so; never borrow someone else's.
- You don't know which pages matter most for job D and can't tell from the site. Ask before planning.
- Your crawl of the site was partial (blocked, page limit, links only appear after scripts run). Say how
  much you covered, and don't call pages orphans from a partial view.
- The owner wants you to change the live site. Hand over the drafts; they make the change.
