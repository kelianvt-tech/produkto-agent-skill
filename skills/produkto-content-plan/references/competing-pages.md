# Competing pages

Having two of the brand's pages on page one for the same search is good news. The trouble starts when
two pages split one search and each sits lower than a single, stronger page would.

## Call it a conflict only when all four are true
1. One search.
2. One intent, checked against the results (step 5).
3. At least two of the brand's pages each carry a real slice of that search's impressions. Our default:
   each gets one impression in ten or more, and the search has at least 100 impressions over three
   months. Larger sites need a higher floor.
4. It costs something: neither page does well, or the wrong one shows (a guide outranking the pricing
   page when people search "<brand> pricing").

## Things that look like a conflict and aren't
- Both pages average inside the top 5. Google is happy showing both; leave them.
- A broad search with more than one meaning, where a guide and a pricing page each catch their share.
- One page holds almost every impression and another picks up the odd stray far down.
- The homepage and one other page for the plain brand name.
- The same page in another language: produkto-international.
- One page reachable at several addresses (http and https, www, a trailing slash, tracking tags): a
  duplication problem for produkto-site-health.
- One page quoted in the AI Overview while a second one ranks below: two places on the page, no fight.

## Steps
1. **Tidy the data.** Web results only. Leave out the plain brand name, but keep brand searches with an
   extra word (pricing, reviews, vs, login): that's where the wrong page tends to win. Search Console
   hides rare searches, so every total is a little short; say so.
2. **List the pages per search** with impressions, clicks, average position and each page's slice.
   Compare the pages against each other. Page figures for one search can add up to more than the
   search's own total, so don't hold them against it.
3. **Look for swaps.** With week-by-week rows (Looker Studio, see `free-data.md`), check which page led
   each week. The leader changing at least twice over two to three months, or a change of leader at the
   same time as a fall, is the strongest sign. An average position mixes many searches; treat it as a
   direction, not a spot.
4. **Bundle into conflicts.** Treat the pages plus the searches they have in common as one conflict. Order them by
   the clicks and impressions involved, then by what those searches are worth to the business.
5. **Check the intent.** Take the most valuable shared searches (one to three) and read the top 10 on a
   phone, in the right country. Then compare the results of each page's own main search: four or more
   pages in common means Google sees one job; three is a toss-up, so let the pages decide; two or fewer
   means two jobs. Read both pages too: do they share an angle, a reader and a format?
6. **Gather what each page has going for it:** clicks and impressions across all its searches, the sites
   linking to it (Search Console's Links report), conversions (GA4), traffic from email, ads and social,
   links from the brand's own pages, its dates, and whether menus, campaigns or newsletters send people
   there. Anything you had no way to see is marked "not checked".

## One decision per conflict
- **Keep both.** The results show two jobs, both pages sit in the top 5, the volume is small, or Google is
  still trying different page types on a broad search.
- **Merge.** One job, two substantial pages, no clear winner, and one combined page would beat both.
  Keep the address with more linking sites, conversions and history; if that's a tie, the one higher in
  the results. Before deciding, filter Search Console to the page you'd retire and read every search it
  earns clicks for: each needs a place on the page you keep. Leave the kept page's title alone unless the
  merge broadens it. Then: move what's worth keeping, send the old address straight to the kept one with
  a permanent (301) redirect, update the brand's own links to point at the kept page, drop the old
  address from the sitemap, and keep the redirect in place for good (Google's guidance on site moves
  asks for at least a year).
- **Give each its own job.** Both are worth keeping and one can honestly serve a different intent. Rework
  that one's title, main heading, opening and focus around its new search, point the brand's links at
  each page by its own job, and link the two to each other.
- **Mark the main copy.** Both addresses must stay for visitors, but the content is nearly the same (a
  print version, colour variants of one product, a republished copy). Put a canonical (the address Google
  treats as the main one) on the copy. Don't use it between two different articles; Google tends to
  ignore it there.
- **Strip the borrowed words.** The wrong page ranks because it uses the right page's wording, often in
  the anchor text of the brand's own links. Take the search out of its title, heading and those link
  texts, and add a plain link from it to the page that should rank.

Don't use noindex or a robots.txt block to choose between two real pages. Noindex removes a page from
Google altogether, and a robots block stops Google reading the page at all, canonical included. A page
with no value of its own (a thin tag page, internal search results) beating a real page is a separate
clean-up job for produkto-site-health.

Google's pick is evidence. Before overruling it, read the page it prefers: it may answer the search better.

Priority: the wrong page on a money search, or real clicks at stake, is **do first**. Same-job posts
splitting a mid-value search are **do next**. Long-tail splits are **later** or **skip**.

## Before recommending a merge, try to break it
- The page you'd retire has more linking sites or conversions than the one you'd keep: swap them or think
  again.
- It sits in the top 3 for searches the kept page doesn't cover: move those parts across, or give each
  page its own job instead.
- Campaigns, newsletters, help docs or partner sites point to it: list them and ask the owner first.
- Deleting a page outright (404 or 410) only suits pages with no links, clicks or sales worth keeping.

## Format of `competing-pages.md`
```
### <n>. <short name>: <decision>, <priority>
- Shared searches: "<q>" (<impressions on each page>), ...
- <page A>: slice <x>%, avg position <n>, clicks <n>, linking sites <n / not checked>, sales or leads <n / not checked>
- <page B>: same fields
- Swaps: <...> (label)   Intent: <n> of 10 results in common (label)
- Reasoning: <2-3 sentences>
- Draft changes: <redirect from -> to / title before -> after / parts to move / links to repoint / canonical>
- Checked before deciding: <linking sites, sales, campaigns>
- What to watch: <the shared searches; the kept page's clicks, impressions, position; equal periods
  before and after Google has recrawled both>
```
Then "Looks like a conflict, isn't" and "What I couldn't check". Everything here is a draft; the site
only changes when the owner changes it. No promise that rankings come back.
