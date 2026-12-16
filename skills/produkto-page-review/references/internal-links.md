# Job D: links between the brand's own pages

You map which of the site's pages point to which, spot pages that are cut off or deep down, and write a
list of links to add or repair, each with its page, sentence, clickable words and the reason a reader
would follow it.

## House rules
- **Relevance first.** Add a link only where someone halfway through the source would likely click on to
  the target.
  Authority alone isn't a reason.
- **Body text, not chrome.** Menu and footer links already sit on every page; putting a page in the footer
  doesn't count as a plan, and footers full of keyword links look like gaming.
- **Caps for one round:** five new links per source page at most, fewer on short pages (one per ~150 words
  of text), one link per target per source. Google names no ideal count; the cap is ours, so pages stay easy
  to read and each round easy to check.
- **Targets must be clean:** never the source itself, never an address that redirects, errors, is noindex,
  points its canonical (the address Google treats as the main one) elsewhere, or is blocked in robots.txt.
- **Descriptive, varied anchors** (the clickable words). They should say what the target is even out of
  context. Use the target's main term on only some links; the rest use natural variations. One identical
  keyword anchor repeated from many pages looks manipulative.
- **No `nofollow` between the brand's own indexable pages.** It weakens the target and helps nothing else.
- **Real links only:** an `<a href="...">` with a real address. Buttons, `onclick`, `<span>` and
  `javascript:` links may never be followed.
- **Ask about orphans first.** Order confirmations, pages built for one ad campaign, or old promotions may be better off
  noindexed, redirected or deleted than linked.
- **Fix depth with structure.** Pages sitting many clicks deep usually point to long paginated archives or
  missing category and hub pages; hundreds of hand-placed links aren't the answer.
- **Automatic related-posts boxes** lean towards the newest pages rather than the most useful, so they
  don't replace links written into the text.

## 1. The pages that count
Agree a short list (5 to 20) of the pages that bring in money or are meant to: pricing, products, services,
categories, booking, sign-up. Note the search each should win. Later findings are sorted by their value to
these pages. If the owner isn't sure, suggest a list from GA4's key events per landing page or from page
type, and get a yes.

## 2. The link map
For every link, note: from, to, anchor, `rel`, placement (inside the text, or menu, header, footer,
sidebar, breadcrumb), and the target's status code.

Free ways to build it:
- Page list: the site's sitemap, usually at `/sitemap.xml` (a sitemap index may list several); robots.txt names the sitemap address on
  its `Sitemap:` line.
- Read each page's `<a href>` tags. Treat anything inside `<nav>`, `<header>`, `<footer>`, `<aside>` (or a
  block called menu, footer or sidebar) as template; anything in `<main>`, `<article>` or the post body as
  text.
- Normalise: full addresses, no `#` parts, no tracking tags, slashes and letter case as the site's
  canonicals have them.
- Can't fetch pages? Ask the owner to paste the page source of the key pages. Copied plain text drops the
  links, so then you can only propose new ones and the owner confirms none already exist.
- When the raw HTML shows far fewer links than a browser, scripts add them. Note it, and use the rendered
  HTML in Search Console's URL Inspection for that kind of page.
- Search Console's Links report (internal links) is a free cross-check.
- An owner who already runs a desktop crawler can export all links in one go; nice, not necessary.

Click depth = the fewest clicks from the homepage to reach a page through real links. For every page,
list: how many different pages link to it from their text, how many template links it gets, its depth,
status, canonical, indexability, and the anchors pointing at it.

State your coverage up front: the whole sitemap, or n pages, and anything that limited you (blocks,
script-built menus, a page cap). Findings depend on it.

## 3. Pages nobody links to
Orphans only show up by comparison: take every page that ought to be live (from the sitemap, from Search
Console's pages with impressions, from GA4's landing pages) and remove every page reachable by clicking from the homepage. What's left
is orphaned.
- A key page, or any page with impressions: Fix now.
- A minor article with no visits: Fix next, or ask if it should stay.
- Orphans on purpose (thank-you, ad pages): Leave it, but confirm they carry noindex if they shouldn't be
  found.

## 4. Pages too deep
Anything indexable four or more clicks from the homepage gets flagged. Treat three clicks as a rule of thumb,
not a Google limit.
- Typical reasons: archive pages going back dozens of pages, categories inside categories, products only
  reachable through filters, articles listed only in the blog archive.
- Remedies in order: link from the matching hub or category page; add it to a hand-picked "start here" or
  "popular" block; add text links from close, strong pages. Pagination as such is fine.
- A key page at depth four or more: Fix next. An old minor article at depth five: Worth doing or Leave it.

## 5. How well the key pages are supported
Per key page: distinct text links in, the share of its links that are menu or footer only, the anchors
used. Raise a flag when it has under three text links, or fewer than the typical page on this site; when
nearly all links are template links; or when the anchors are identical or say nothing. Measure against this
site, not a published average.

## 6. Pages just off page one
From a Search Console page export, take pages averaging around positions 5 to 20 whose impressions are
among the site's higher ones. Open their searches and confirm they're searches the page should win. A
page of the wrong type, or a search split between two of the brand's pages, needs produkto-content-plan
before any links.

## 7. Broken and wasted links
- Pointing at an error (404, 410, 5xx): send it to the right live page, or delete it. Template-wide or
  across many pages: Fix now. A single text link: Fix next.
- Pointing at a redirect: put the final address in the `href`. In a template, or a chain of hops: Fix next.
  One text link, one hop: Worth doing, since Google follows it anyway.
- Pointing at another version of the address (http, tracking tags, slash mismatch) or a noindexed page:
  switch to the main address.
- `nofollow` on a link to one of the brand's own indexable pages: take it off. On login, basket or account
  links: Leave it.
- Anchors that say nothing ("here", "read more", "learn more", a raw address), and linked images without
  alt text: rewrite. A card with a descriptive title link plus a "Read more" button: Leave it.
- An important page reachable only through a button or script: Fix now.

## 8. Choosing where each new link comes from
For each target, pick three to eight sources that: deal with a neighbouring subject, ideally the step a
reader takes just before the target (a how-to before the product that does it, a comparison before the
price page); are live, indexable, main addresses; earn clicks, rankings or outside links themselves (Search
Console clicks per page, the Links report); don't link to the target yet; and are under the cap. Find them
with `site:<domain> "phrase"` searches or with pages that share the target's Search Console searches.

## 9. Writing the link
- Look in the source for a sentence that already mentions what the target covers, and link the words in
  it that name that thing.
- Show the sentence before and after. When none fits, add one sentence that tells the reader something
  real, using only what the brand's pages state. A bare "see our guide" sentence doesn't qualify.
- Anchors: about two to six words, specific, not reused on the same page for a different target. For any
  one target, the same anchor at most twice across all its sources.

## 10. Hub pages
Five or more pages on one subject with nothing that gathers them need a hub: an existing category, a main
guide, or a new page (drafted with produkto-writer). The hub links out to each with a line of context; each
links back up once, near the top. For larger topics, or when it's unclear which pages should exist at all,
use produkto-content-plan.

## 11. Final check
- Caps respected, no self-links, no doubled target on one source.
- Each target loads, is indexable and is its own main address.
- Each link has a reader-facing reason and an exact sentence.
- Sorted by priority, then by business value of the target.

**If the brand sells products online:**
- List products that belong to no collection (category) page; each needs at least one.
- Buying guides should link to the products they discuss, and each product to the guide that helps people
  choose it.
- Filtered and sorted listing addresses multiply fast; link to the collection itself, never to a filter
  combination. Filters and variants in depth: produkto-shopping.

## Template: `internal-links.md`
```markdown
# Internal links: <site> (data from <date>)

**In short:** <a sentence, e.g. "11 pages get no links from other pages' text; the price page gets 2">
**Biggest issue:** <a sentence>
**Start with:** <a sentence>

Coverage: <whole sitemap of n pages / sample of n pages / n pages pasted by the owner>

## Key pages today
| Page | Search | Text links in | Typical page here | Template links | Depth | Position |
|---|---|---|---|---|---|---|
| <address> | "<search>" | | | | | <n or not checked> |

## New links (<n>)
### 1. Fix next · from <source> · to <target>
- Words to link: "<anchor>"
- Sentence today: "<quote>" (or: new sentence placed after "<quote>")
- Sentence with the link: "<text with the [anchor] marked>"
- Reader's reason: <...> · solves: <orphan / too deep / just off page one / thin support / hub>
- Evidence: <what you saw> · observed / from a tool / guessed

## Repairs
- Fix now: <n> pages send people to <address> (error) from <placement>; switch to <address>.
- Fix next: <n> links hit <address>, which redirects to <final>; update them.

## Orphans and deep pages
| Page | Problem | Impressions | Proposed decision (owner confirms) | Priority |
|---|---|---|---|---|
| <address> | orphan / depth <n> | <n or none> | link / noindex / redirect / remove | |

## Hubs
- <subject>: hub at <address or "new page">. Missing: hub to <pages>; <pages> back to hub.

## Leave it
- <looks off>: <why it's fine>

## Not checked
- <e.g. script-built menus not seen; no outside-link data, so source strength is a guess>

## Next
- <Produkto skill>: <why>
```
