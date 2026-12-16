# Sub-questions behind a buyer question

AI search doesn't answer a buyer question in one look-up. It runs narrower searches and builds the
answer from what they return. Each of those is a sub-question. The job is to know which ones the
brand's pages answer, which they don't, and which other sites will always answer.

## Write them as searches, not chat
Short, the way an engine would look something up: "standing desk weight limit", not "can you tell me
how much weight a standing desk holds".

## Cover these kinds
- **Meaning:** what is X, what does Y mean.
- **Comparing:** X vs Y, X or Y for a need.
- **Cost:** price, plans, cheapest, fees, free option.
- **Other options:** alternatives to X, cheaper than X.
- **Who it's for:** for beginners, for small teams, for a sector, for a country.
- **Limits and fit:** works with, sizes, compliance, languages, budget.
- **How to:** set up, use, choose, switch.
- **Trust:** reviews, is it legit, complaints.

**If the brand sells products online,** add: size and fit, materials, what's included, delivery time,
returns, stock. Price, stock and delivery sub-questions may be answered from the product feed (Google
Merchant Center), so check the feed before writing copy: produkto-shopping.

## Where to find them, and the label
| Source | Label |
|---|---|
| "People also ask" questions (as seen) | `observed` |
| Treating those as the engine's look-ups | `guessed` |
| Long or question-style Search Console searches (filters in `free-data.md`) | `measured` |
| Bing AI Performance grounding searches | `measured` (a sample, and only of what the site already wins) |
| Topics and criteria that come back across several AI answers | `guessed` |
| Searches an AI app shows it ran | `observed` |

Watch the extra words that keep turning up (a year, "for", "price", "reviews", "vs"): they point to
the facts an engine wants to confirm. Fold near-duplicates together, cut anything outside the brand's
business, and count how many sources
and runs each one came up in. Never write "this question fans out into N searches": it changes run to
run.

## Status for each sub-question
- **Answered:** the right page has a section that settles it without needing the rest of the page.
  Note the address and the heading.
- **Weak:** mentioned, but no direct answer, or the key fact (a price, a limit) is missing.
- **Hidden:** only in a tab, an image, a PDF, or text that loads with JavaScript.
- **Wrong page:** the answer lives somewhere with another purpose (pricing buried in an old blog post).
- **On two pages:** two of the brand's pages answer it: stage 5.
- **Missing:** nothing on the site answers it.
- **Answered elsewhere:** the top results are reviews, lists, forums or videos. A page of the brand's
  own rarely wins these. Route to produkto-lists, produkto-reviews, produkto-community or
  produkto-youtube.

Then search it yourself and note where the mapped page shows up (top 10, 11 to 30, not found, or
another of the brand's pages instead), and whether an AI Overview appears and whom it cites (this
moves day to day; say so).

## Decide
- **Add a section** (the default): a reader asking it is doing the same thing as a reader of a page the
  brand already has, or its results overlap that page's main search (see `page-map.md`). Weak and hidden answers are
  fixed where they are. A clear answer of a few sentences with the fact beats a long section.
- **Add a page** only if all hold: its results barely overlap any existing page's; it calls for another
  format or purpose (a comparison, a setup guide, a calculator); it has demand or sales value; and the
  brand has something of its own to add that today's results lack (its facts, data, experience).
- **Leave it** when it's a common definition the brand can't improve on (one sentence on the hub is
  enough), when it's answered elsewhere, or when it isn't the brand's business.
- Guards: synonyms, cities and segments only get their own page if they have their own facts; no near
  copies with one noun changed; ask of every new page "would the brand still put this up if AI search
  didn't exist?"; at most 3 new pages per buyer question per round. More than that is a stage 7 question. Google's own guidance on
  its AI features warns against making separate content for every variation of a search to manipulate
  rankings or AI answers.
- Priority: missing or wrong answers about price, availability and "does it do X" are **do first**;
  comparisons, who it's for and limits **do next**; definitions and how-to **later**.

## Spec each addition
Heading in the buyer's words, the answer its first few sentences must give (naming the brand), the facts
needed and who confirms them, and the links in and out. Sections on existing pages go to
produkto-page-review; new pages get a brief (stage 8).

## Format of `sub-questions.md`
```
## Buyer question: <question>   (state today: named / cited / both / neither)
- <sub-question> | kind | seen in: <sources, runs> | page: <address#heading or status> |
  shows up: <top 10 / 11-30 / not found / other page> | decision | priority | label, confidence
```
Then "Build list" (sections and pages to add), "Answered elsewhere" (with who owns the results and the
skill to route to), "Leave it", and a re-check plan for produkto-results: the same buyer questions, the
same apps, 2 or 3 runs each, after Google has recrawled the changed pages, then monthly. A change only
counts when it holds across two monthly checks.
