# Page type: does the page match what ranks

Treat the results page as the job description. When Google fills the top 10 with category pages, an
essay is the wrong kind of page, and editing it won't change that. Get the type right first, then the
angle, then the depth.

## Pin down the search
The search, country, language, device (mobile in the brand's main country unless told otherwise) and
the date. Note whether it's local (a city, "near me", a map), someone else's brand, or has more than one
meaning.

## Read the top 10
For each normal result write down: position; kind of site (brand, publisher, marketplace, forum,
government or school, video site); page type (guide, list, product, category, tool or calculator,
template, comparison, review, video, forum thread, local page, homepage, news, glossary); format clues
(steps, a table, a numbered "best" list, a price list, an embedded video); the angle in its title (a
year, best, cheap, for beginners, for a group); and its date if it shows one.

Then list the boxes in order from the top: ads, the AI Overview (with whichever sites it links), a featured answer,
"People also ask" (copy the questions), videos, forum discussions, a map, shopping rows, news, a
knowledge panel.

The top 3 to 5 count most: they show what wins. Places 6 to 10 show what Google puts up with.

## Name the pattern (our house bars)
- **Type:** 6 or more of the 10 share one = match that (high confidence). 4 or 5 = it leads, with a second
  type behind it. Nothing above 3 = mixed.
- **Angle:** a word that appears in 4 or more titles (a year, "for small teams", "free") is part of what
  the searcher wants.
- **Depth:** compare what's covered, never length. Which subtopics do most top results include? Do they
  have tables, prices, photos, their own data, or just a short answer? Don't set a word count.
- **Freshness:** if most results carry a date from the past year, or the topic keeps changing (prices,
  software, rules), being up to date is part of it. Only change a page's date when its content changed.

## What each box tells you
- **Map:** the searcher wants somewhere nearby. Hard to win without a local presence.
- **Shopping rows:** the searcher is ready to spend; Google leans on product and category pages here, and
  guides seldom get in. **If the brand sells products online,** treat it as a category or product page
  job and send product data gaps to produkto-shopping.
- **Videos:** the searcher wants to see it done. A video on the page helps and can rank by itself; see
  produkto-youtube.
- **Forum discussions:** the searcher wants other people's experience. The page needs real use, real
  examples and honest downsides, and produkto-community is worth a look.
- **"People also ask":** short answers under headings that match the questions.
- **AI Overview:** the quick answer is already on the results page, so the page has to offer what a
  summary can't: help deciding, a tool, real data, depth.
- **One brand's knowledge panel or site links:** the searcher is looking for that brand. Not winnable
  unless it's this one.
- Don't plan FAQ or HowTo markup to win special results; Google stopped showing them. Answering "People
  also ask" questions in the text still helps readers.

## Mixed results
Count each slice and where it sits (guides at 1, 3, 6; vendor pages at 2, 4, 7). Go for the slice that
suits the brand and holds the higher places. If two slices are both worth having, make two pages and
link them. A nearby search with cleaner results ("what is X" against "X software") may be the better
target.

## Where the searcher is
Has a problem / exploring ways to fix it / weighing options (best, vs, alternatives, reviews, price) /
ready to buy, book or sign up / already a customer (login, help). Then write down what they want to do
right after reading. Top results usually put that action near the top of the page.

## Read the brand's page the same way
Type, format, angle, depth, how current it is, what fits on a phone screen before scrolling, and what it
asks the reader to do next. In Search Console, filter to the page: if most of its impressions are for
other searches, Google reads the page as serving another intent.

## Verdict
- **Fits.** Same type as the winners, the main angle covered, similar depth, current, and the obvious next
  step is there. The trouble lies somewhere else (links, authority, crawling, the title): route it.
- **Partly fits.** List each change with before and after and a priority: the angle of the title and main
  heading; an opening that answers the search in two or three sentences; the missing table, steps or
  prices; subtopics most winners cover; "People also ask" questions worth answering; facts to bring up to
  date; the next step moved near the top. These go to produkto-page-review.
- **Wrong type.** Say which page is needed (for example a category page, a landing page or a free
  tool) and where it would live. Then choose what to do with the current page: point it at a different search whose results
  do match it (show the evidence), keep it as a support page pointing readers to the new one, or fold it
  into the new one. If the winning type is something the brand can't or shouldn't build (marketplace listings,
  a tool it can't maintain), say so and suggest another search. "Skip it" is an acceptable answer.

Never promise that matching the type brings rankings.

## Format of `page-type.md`
```
# "<search>" -> <address> (<country>, <device>, read on <date>)
Results: type <x> (<n>/10), next <y> (<n>/10); angle; depth; freshness; boxes; mixed or not;
buyer stage; next step; evidence label
The brand's page: type, angle, depth, freshness, next step; searches Search Console sends it
Verdict: <fits / partly fits / wrong type> and why, in 2-3 sentences
Changes: <before -> after, priority, evidence>
If another page is needed: <type, address, search>; current page: <point elsewhere / support / fold in>
What I couldn't check
```
