# Guides, how-tos, buying guides, refreshes and other-language versions

All of these follow `writing.md`. Length comes from answering the question fully, not from a target
word count; most land between 900 and 1,800 words.

## How-to
For a reader who wants to get something done.
1. H1 that names the task ("How to ...").
2. Summary: what to do, in 2-3 sentences.
3. What you need first, only if something is needed (an account, a tool, a measurement).
4. The steps, high on the page, numbered. Each step: a verb first, what to do, a line on why, and
   what the reader should see when it worked. Screenshots where a step happens on a screen.
5. If it goes wrong: the 2-4 problems people actually hit, with the fix.
6. Other ways to do it, if the pages that rank cover them.
7. 3-6 FAQs, each answer starting with the answer.
8. Closing line: the next step, often the brand's own page for it.

## Buying guide (helping someone choose)
The shape Produkto uses for stores, and it works for any brand helping a buyer choose:
- **Title:** the buyer's question, or a plain "How to choose ..." line.
- **Dek (1-2 sentences):** answers the title and names the 1-2 options from the brand that best fit.
- **At a glance:** 3-4 short rows (Who it's for / What to look for / Start with).
- **4-7 sections**, each heading a buyer question. At least one section helps the reader choose by
  situation, size or budget. Each brand option recommended in one section at most.
- **0-1 small table** where buyers compare options, with stated values only.
- **4-6 FAQs** buyers really ask.
- **Closing:** one line pointing to the option that fits the whole guide.
Rules for this shape: a guide recommends the brand's own options where they genuinely fit; it doesn't
name or criticise other brands (that's a comparison page, see `comparisons.md`). Prices only when the
question names a budget. General category knowledge is fine when stated as general, never as a promise
about the brand's product. A statistic is fine when the source, date and measure are named. Don't write
to the reader about AI or search unless that is the topic. For software companies, send head-to-head
and alternatives work to `comparisons.md` rather than forcing it into a guide.

## Use-case or role guide
For "X for dentists", "X for small teams", "X for wet climates".
- Why this reader's situation is different, in their terms.
- 2-4 real workflows or situations from that job, step by step.
- What to use or set up, and in which order.
- Tips by scenario, then the risks and limits.
- FAQs. Examples come from the job itself, never generic productivity talk. No medical, legal or
  financial claims unless the brand's sources back them and an expert signs off.

## Refresh (a page that already exists)
1. Read the live page and its Search Console searches (last 3 months). Note what is ranking-sensitive:
   the address, the title, the H1 and the sections that the searches match.
2. **Keep the address.** Keep the title and meta description by default when the page gets impressions.
   A change to the address, title or H1 goes in a separate "needs your OK" list with the reason.
3. Fix in this order: facts that went stale (prices, names, steps, dates), the answer at the top,
   sections that no longer match what people search, FAQs, internal links, examples.
4. Don't restructure beyond what the brief asks.
5. If the brand already wins the question this page is for (from `answers.jsonl` or the owner), change
   only what's wrong. Don't rewrite what works.
6. Change the "last updated" date only when the facts or advice changed, not for typos.
7. Hand back the changes as before and after, section by section, plus the full new page.

## Other-language version of one page
The site setup (folders, hreflang tags, the default version) belongs to produkto-international. For
the page itself:
- Find the phrases people search with in that language and market (Search Console filtered to the
  country, the search box suggestions, the top local results). Don't translate the English phrase
  word for word.
- Match what ranks locally: page type, sections, how formal the tone is.
- Local currency, units, spelling, delivery and legal details from the brand's own local pages.
- Keep the facts identical. If a brand fact isn't stated for that market, it's an `[ask: ...]`.

## draft.md layout for these pages
```markdown
title: <under ~60 characters>
meta_description: <under ~155 characters>
url: /<short-name>
updated: <YYYY-MM-DD>
main_question: "<buyer question>"

# <H1>
<summary / answer block>
<sections>
<FAQs>
<closing line>

## Questions for you
## Photos and screenshots still needed
## Links: add to this page / link to this page from
## Next
```
For a refresh, add "## What changed and why" (before / after per section) and "## Needs your OK"
(address, title or H1 changes).
