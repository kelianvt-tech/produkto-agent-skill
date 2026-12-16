# Before/after snapshot

When a site loses search traffic after a change, the cause is often one small line: a `noindex` that
stayed on, a canonical that now points elsewhere, a robots.txt rule carried over from the test site. A
snapshot taken before the change and compared afterwards finds these in minutes. Search Console shows the
same problems days later. Use both.

## 1. Choose the URLs (20-200, one host per list)
- the home page
- the pages that bring the most clicks (Search Console, Performance, the Pages tab, over the last three
  months)
- one or two of each kind of page the site has (collection, product or service, article, location, help)
- every page that leads to a sale or an enquiry
- two test URLs: one that is meant to stay out of search (cart or internal search) and one meant to
  redirect. Should either one start acting like an ordinary page, the comparison flags it.

One URL per line in `produkto/<domain>/site-health/snapshot/urls.txt`, `#` for notes. Leave out pages
that change for each visitor (A/B tests, personalised pages), or they'll show changes every time.

## 2. The "before" snapshot, taken before the change goes live
```
python3 scripts/snapshot.py take produkto/<domain>/site-health/snapshot/urls.txt produkto/<domain>/site-health/snapshot/before.json
```
The script path is relative to this skill's folder; the files sit in the working folder. For each URL it
stores the status, where redirects end, the canonical, robots tags and the `X-Robots-Tag` header, the
title, the H1 headings, the meta description, how many words arrive in the HTML, how many internal links,
the hreflang codes and the structured data types. For the whole site it stores robots.txt and the number
of URLs in the sitemaps. It does not run JavaScript, and it doesn't record each redirect step, speed,
share tags or link targets: check those by hand when the change touches them. Compare live with live and
staging with staging, never one against the other.

## 3. After the change
```
python3 scripts/snapshot.py take .../urls.txt .../after.json
python3 scripts/snapshot.py compare .../before.json .../after.json .../changes.md
```
Each row gives the label, the URL or "robots.txt" or "sitemaps", what changed, and the old and new value,
the most serious at the top.

What gets which label:
- `Fix now`: an indexable page that now carries `noindex`; a canonical now naming a different URL; a page
  that used to load and now fails; robots.txt newly blocking all bots, Googlebot or Bingbot; robots.txt
  itself failing to load; the sitemaps listing zero URLs; a page that now redirects to the home page.
- `Fix next`: a changed title or H1; structured data types that disappeared (also when a JSON-LD block
  stops parsing); a new redirect; a canonical that vanished; changed hreflang; internal links falling by
  more than three in ten (often a lost menu or footer); sitemaps listing over a tenth fewer URLs; the word
  count moving by more than three in ten; a cart or search page that lost its `noindex`; a URL from the
  list that is gone; robots.txt newly blocking some other bot; an allow line taken out.
- `Worth doing`: the meta description changed. Confirm someone meant it, and that it isn't a template's
  fallback text.
- `Leave it`: word counts moving a little (prices, dates and rotating blocks do that).

## 4. Sorting real problems from noise
- Check every `Fix now` yourself before reporting it: the page source, the response headers in DevTools,
  or the live test in URL Inspection. Make sure it isn't a firewall page, a CDN error or a slow response.
- Work out which part of the change caused it (a theme setting, a new app, a template, an environment
  setting) and write the undo or the fix for the owner. Don't apply it.
- When a change was intended, write down why and then take a fresh "before" snapshot. Never refresh the
  baseline automatically after each run: that would hide the very problems this exists to catch.
- If the script gets 403, 429 or challenge pages, the comparison means nothing. Ask the owner to let it
  through, or check those pages by hand.

## 5. What to watch in Search Console afterwards (add it to `changes.md`)
- On the day: put a note on the Performance chart so anyone reading it later sees when the change went
  out.
- First three days: run URL Inspection's live test on 5-10 of the key URLs (indexing allowed? which
  canonical did Google pick? does the rendered HTML look right?) and open the robots.txt report.
- First four weeks, in Page indexing, look for the following reasons growing after the change date: the
  noindex exclusion, the robots.txt block, the "alternate page" canonical reason, not found, server
  errors and redirected pages. In Crawl stats: jumps in errors or in response time.
- Performance: the 28 days after against the 28 before, matching weekdays, by page and by search. Fewer
  clicks while impressions and position hold usually means the listing in results changed (a rewritten
  title, a lost rich result). Fewer impressions points to indexing or ranking. If only one kind of page
  dropped, look at that template.
- The Shopping and Enhancement reports: fewer valid items after the change means structured data broke.
- On a small site with few clicks, compare the changed pages against some that weren't touched before
  blaming the change. Deeper traffic analysis is for **produkto-results**.

## 6. Checklist to give the owner before the next change
- the new robots.txt compared against the live one, with no blanket test-site block going out
- no `noindex` tag or header on live templates; the test site protected by a password, not only noindex
- canonicals use the live domain and `https`, and name the page itself on indexable pages
- every renamed or removed URL redirects once, to its nearest match
- each template still outputs its own title, H1 and description, not the bare site name
- valid structured data on one URL of each template
- sitemaps build, list only indexable self-canonical 200 pages, and robots.txt names them
- menus and footer links come in the HTML the server sends; nothing links to the test site
- a snapshot of the test site, against its own baseline, has no `Fix now`, and the change can be undone

A developer who wants this on every release can run the same two commands in the build pipeline: the
comparison ends with exit code 1 when any row is `Fix now`.
