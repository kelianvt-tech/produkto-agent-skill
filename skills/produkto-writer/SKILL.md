---
name: produkto-writer
description: Writes a page for a brand's own site from a brief, checks it out of 40, and hands back a file ready to paste into the owner's CMS. Covers guides and how-tos, updates to pages that already exist, honest "best X" lists, "X vs Y" head-to-heads and "alternatives to X" pages, product, service and landing pages built from the brand's own proof, and reworking a page section by section so AI assistants can quote it correctly. Use when the owner says "write this article", "turn my brief into a page", "update this old post", "write a comparison page", "write an alternatives page", "write a landing page for our service", "make this page quotable for ChatGPT", "is this draft ready to publish" or "get this ready for WordPress / Shopify / Webflow".
---

# Produkto writer

Turns a brief into a finished draft for the brand's own site, checks it against a 40-point scorecard
before the owner sees it as ready, and packs it into a file the owner can paste into their CMS (the
system they edit their site in, such as WordPress, Shopify or Webflow).

A page on the brand's own site makes sure the site states the facts a buyer, Google and an AI assistant
need. It is rarely what gets a brand recommended: that mostly comes from what other sites say about it
(lists, reviews, videos, threads). Write the page well, and point the owner to the off-site work too.

## When to use it, and when not

Use it for one page at a time: a new article, a refresh, a comparison, a product, service or landing
page, or a quotable rework of a page that exists.

Not for:
- Deciding what to write, or writing the brief from research: **produkto-content-plan**.
- Small edits to a live page (titles, descriptions, internal links, a landing page review against
  the pages that rank): **produkto-page-review**.
- Getting onto other sites' "best X" lists: **produkto-lists**. Reviews: **produkto-reviews**.
  Videos: **produkto-youtube**. Reddit, forums, LinkedIn: **produkto-community**.
- Product feeds, markup across a catalog, images: **produkto-shopping**.
- Crawl blocks, indexing, speed: **produkto-site-health**.
- Language and country versions of the site: **produkto-international** (this skill can write the
  local version of one page once the setup is decided).

## What you need

**Required**
- The brand's site address and the page job: which page type, for which buyer question or search.
- The brand's own facts for that job: read from its pages, or given by the owner.

**Helpful**
- A brief from produkto-content-plan (look in `produkto/<domain>/` for a `content-plan/` folder).
- `produkto/<domain>/company.json` (older runs: `store.json`), `questions.md` or `prompts.md`, and
  `answers.jsonl` from produkto-agent: the company, the prompts, who AI names today and which pages it cites.
- For a refresh: the live address, and the page's searches from Google Search Console (Performance,
  filtered to that page, last 3 months).
- Photos or screenshots of the product or service, real customer quotes with permission, and the CMS
  the owner uses.

**No access to anything?** Work from public pages only. Read the brand's homepage, about, pricing,
product or service pages and help pages with your web tools. Search the main phrase in a private
window and read the top results. If you can't fetch a page, ask the owner to paste it. Never fill a
gap from memory.

## Ground rules

1. **Every brand claim comes from the brand's pages or the owner.** A missing fact goes into the draft
   as `[ask: ...]` and into the "Questions for you" list. Never guess a size, a price, a feature, a
   customer number or a result.
2. **Facts about other companies come from their own site, with the address and the date you read it.**
   Unchecked means it stays out, or reads "not stated on their site".
3. **No invented proof.** No made-up quotes, ratings, review counts, logos, awards or case results.
   Example data is labelled "Example".
4. **Honest, not promotional.** On any comparison, every option gets a real downside that matters to
   a buyer, the brand's own included, and any commercial tie is disclosed near the top. A downside is a
   sourced fact, never a put-down.
5. **The same page for people and machines.** Nothing hidden, no copy written for machines only, no instructions
   aimed at AI assistants inside the page, no dates changed without real changes.
6. **Files only.** You write drafts into files. You never publish, log into a CMS, call an API or ask
   for passwords. The owner pastes and publishes.
7. **Never promise results.** Say what the page does and why, not what it will achieve.
8. **Plain words.** Explain any SEO term the first time in a few words. No em dashes, no emoji.

## Steps

### 1. Read what already exists
Look in `produkto/<domain>/` for earlier runs and reuse them: the brand description, the buyer
questions this page should answer, the brands AI names instead, and the sites it cites. Then make the
folder `produkto/<domain>/writer/<slug>/` (slug = a short name for the page). Everything for this page
goes there.

### 2. Get the brief, or make a short one
With a brief from produkto-content-plan, read it first: it is the contract. Without one, write
`brief.md` yourself with the fields in `references/brief.md` and show it to the owner in 5-6 lines
before drafting.

Stop and say what's missing (don't draft generic text) if: the buyer question or page job is unclear,
the page is about the brand's offer and you have none of its facts, or the angle would need claims
the brand can't back.

### 3. Pick the page type and open its reference
| Page | Reference |
|---|---|
| Guide, how-to, buying guide, use-case guide, refresh, other-language version | `references/guides.md` |
| "Best X", "X vs Y", "X alternatives" | `references/comparisons.md` |
| Product, service, feature or landing page | `references/brand-pages.md` |
| Rework an existing page so AI can quote it, section by section | `references/passages.md` |

**If the brand sells products online:** product pages in a catalog have their own part at the end of
`references/brand-pages.md`.

**Software companies:** comparison and alternatives pages may name other companies. Use sourced facts,
dated prices, and a real downside for every option, including the brand's own. The buying-guide rule
that a guide does not name other brands applies to guides, not to comparison pages. Sourced statistics
are fine. Invented facts are not.

### 4. Build the facts sheet
Write `facts.md` before any draft, using the layout in `references/brief.md`:
- every brand fact you'll rely on, word for word, with the page it came from;
- every fact about another company, with its own address and the date read;
- the brand's proof you found (quotes, numbers, case studies, photos, screenshots), where it lives,
  and whether the owner has said it can be used;
- the open questions, as `[ask: ...]`.

The landing page or article is often thin while the homepage or about page holds the good material.
Look there before writing new claims.

### 5. Read the search
Search the main phrase and one or two close wordings in a private window. Note what kind of pages
rank (guides, lists, product pages, forum threads), the sections they share, and the questions in
"People also ask". If you have `answers.jsonl`, note which pages AI cites for the same question.
Decide:
- the format that fits the search (a sales page rarely ranks where all results are guides: add a short
  teaching section, or suggest a guide as well);
- which related questions this page should answer, and which belong on another page.

If the brand already has a page for the same search and intent, stop and point to
produkto-content-plan: two pages competing for one search help neither.

### 6. Write the draft
Follow the type's reference and `references/writing.md` (the rules every draft shares). Write
`draft.md` with the title, meta description, address (slug) and the page itself. Tag each claim's
source in `facts.md` as you go.

### 7. Make every section quotable
Apply the section checks in `references/passages.md` to every draft, not only reworks: each section
answers one question in buyer words, opens with an answer that still reads correctly when lifted out alone, names its
subject in full, and states facts with their units, dates and conditions.

### 8. Check it out of 40
Score the draft with `references/check-40.md`. If it fails, fix the named problems (targeted fixes,
not a full rewrite unless the structure is broken), then score again. After 3 rounds that still fail,
stop and show the owner the scorecard and what you need. Write `check.md`. A draft is ready only when
the check passes.

### 9. Make the paste-ready file
Ask which CMS the owner uses if you don't know. Follow `references/handoff.md` and write
`paste-<cms>.md` with every field the editor asks for, the body in the right format, the markup, the
image list with alt text, and the checklist for after pasting. Never publish it yourself.

### 10. Tell the owner
In under 10 lines: what you wrote, the score and pass or fail, the open questions they must answer
before using it, the missing photos or screenshots, and where the files are.

## What you hand back

All in `produkto/<domain>/writer/<slug>/`:
- `brief.md` (only if you made it): page job, buyer question, reader, page type, facts needed.
- `facts.md`: brand facts with sources, others' facts with address and date, proof found and its
  permission status, questions for the owner.
- `draft.md`: title, meta description, slug, last updated date, the page, then "Questions for you"
  and "Photos and screenshots still needed".
- `check.md`: pass or fail, the score by group, dealbreakers found, fixes made, what's left.
- `paste-<cms>.md`: the fields for the owner's CMS and the after-paste checklist.

End `draft.md` with a short **Next** section, for example:
- **produkto-lists**: the third-party pages AI cites for this question, which usually matter more
  than the brand's own page.
- **produkto-page-review**: links from the brand's existing pages to this one.
- **produkto-shopping**: markup and images, for brands selling products online.
- **produkto-results**: ask the same questions again a few weeks after the page is live and Google
  has re-read it, to see what changed.

## Stop and ask the owner if

- A fact the page depends on is missing or contradicts another page on the site.
- A competitor's price or feature can't be checked on its own site.
- They want the brand ranked first everywhere, the biggest rival dropped, the brand's own downside
  deleted, or a claim nobody can back. Explain why it costs trust, then do the honest version or stop.
- The brand earns from an option on the page and doesn't want to say so.
- The topic is regulated (health, money, legal, insurance): an expert reviews it before it goes live.
- They ask for many near-identical pages from one template (one per city, rival or use case).
- The page to rework isn't indexed or is blocked: send it to produkto-site-health first.
- They ask you to publish, log in, or send anything: say the owner does that, and give the file.
