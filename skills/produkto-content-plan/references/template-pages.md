# Template pages: should we build many pages from data at all?

A hard yes or no, not a rollout plan. Use it when someone wants dozens or thousands of pages from one
pattern ("<product> for <industry>", "<service> in <city>", "<tool> integration"), or when pages like
that are already live and many of them sit unindexed in Search Console.

Say this before anything else: Google's spam policies name **scaled content abuse** (large numbers of
pages produced to rank that give readers little, whether written by people, templates or AI) and
**doorway pages** (near-copies for each city or region that all lead to the same place). Templates
aren't the problem. Pages that say nothing new, at volume, are.

## Two conditions, both required. Miss either one and the answer is no.
1. **Demand across many variations.** The pattern repeats with lots of different words in the changing
   slot, each with some demand, and Google already shows pages of that pattern for them.
2. **Facts of its own on every page.** Things only that page can tell a reader: counts, prices, specs,
   steps, lists, dates, reviews, comparisons worked out from the data. Changing the city name, or
   having AI reword one paragraph thousands of times, gives a reader nothing.

## The check
| Question | Free way to check | Answer and label |
|---|---|---|
| Is the pattern real? | Search it with ten different words in the slot. Does autocomplete offer them, and do the results show pages built on that pattern? | |
| Is demand spread out? | Search Console and Bing Keyword Research: lots of variations with a little demand each, or one big term and almost nothing else? | |
| Is the data there? | Open the data as a spreadsheet, pick 20 rows at random (not the 20 best), and count the filled-in fields that are specific to each row | |
| Is it better? | Would a searcher get their answer faster or more fully here than on whatever ranks first today? | |
| Can the brand publish and maintain it? | Does it own or have rights to the data, and who keeps it current? | |
| How risky is it? | Against scaled content, doorway, thin affiliate (if the pages carry affiliate links) and site reputation (if the content belongs to someone else) | low / medium / high |

**Verdict:** Go, Small test, or Don't. For Don't, name the smaller thing that serves people better: a
handful of pages written by hand, one hub with a section per item, or a single tool page.

## Every page must pass this before Google may index it
- [ ] The fact the search is really after is on the page, and current.
- [ ] It has several facts of its own besides the name (set how many from the 20-row sample).
- [ ] It isn't empty ("0 results", "coming soon", placeholder text).
- [ ] Its main content differs from the closest similar page in more than the name.
- [ ] The answer sits in the page's HTML, not only in something JavaScript loads later.
- [ ] It loads normally and names itself as the main copy (canonical).
- [ ] A hub page that's useful on its own links to it, and so do a few related pages.
- [ ] Its title and main heading carry the changing word and one real fact from the data.
- [ ] Structured data covers only what the reader can see.
- Pass: it can be indexed and goes in its own sitemap. Fail: don't build it, or build it with noindex and
  leave it out of the sitemap. Never block such pages in robots.txt: Google has to read them to see the
  noindex.

## If the verdict is Go or Small test
Plan only a first small batch: the strongest pages by data and demand, a few dozen up to a couple of
hundred, in their own sitemap file, watched in Search Console's Pages report until most are crawled. If
most crawled pages stay out of the index ("Crawled, currently not indexed" usually means Google wasn't
convinced they're worth it), stop and tighten the gate, add data, or combine pages. Anything beyond the
first batch is its own project with its own owner; say that rather than planning it here.

## Format of `template-pages.md`
```
Found / Biggest risk / First move (Go, Small test or Don't)
Decision: <...> (label, confidence)   Policy risk: <low / medium / high>, why
Pattern: <head> x <changing words>: <n> possible, <n> would pass the gate (from the 20-row sample)
Facts of its own per page: <fields>
The smaller option, if Don't: <...>
Gate checklist (as above)
What I couldn't check
```
