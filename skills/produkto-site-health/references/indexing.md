# Status codes, redirects, indexing, canonicals, speed

Always read the raw response first (status, headers, raw HTML): those are read before any rendering, and
can stop rendering from happening.

## Scope
Under about 10,000 URLs: check everything you can. Larger: list the templates (home, collection or
category, product or service, article, tag, search, page 2+, filters) and check a sample of 20-50 per
template: some of the best pages in Search Console, some picked at random from the long tail. A problem on 3 or more samples of one
template is a template problem: report it as likely on all of them, and say how to confirm.

## Status codes
| What you see | Label |
|---|---|
| Server errors or timeouts on templates meant for search | `Fix now` (Google slows down and later drops URLs that keep failing) |
| Public pages refused with 401 or 403 (often the firewall, a bot check or a block on some countries) | `Fix now` |
| Links in the menu or on many pages pointing at 404s | `Fix now`; elsewhere `Fix next` |
| A deleted page answering 404 or 410 | correct, leave it |
| Soft 404: empty collection, "no results", an app's "not found" view, all answering 200 | return 404/410, or give the page real content |

## Redirects
- A permanent move uses 301 or 308. A 302 or 307 kept for months instead: `Fix next`.
- Loops: `Fix now`. Chains of two or more hops behind internal links or well-linked old URLs: `Fix next`.
- Fix internal links at the source (edit the link), don't add another redirect on top.
- Prefer redirects on the server; a JavaScript redirect only works if rendering succeeds.
- Address variants: request `http://` and `https://`, with and without `www`, for the home page and one
  deeper page. All should land on one HTTPS address in a single 301. Two versions both answering 200:
  `Fix now`. Trailing slash, capitals, `index.html` and tracking parameters each settle on one URL.
- A valid certificate on every host; `https://` in canonicals, sitemaps and internal links. Scripts or
  frames loaded over `http` on an `https` page break: `Fix now` if something stops working.

## Links, depth and endless URLs
Google follows plain links (`<a href="/path">`), not click handlers, `href="#"`, `javascript:` links or `#/route`
addresses. Pages that should rank but sit five or more clicks deep, or are reachable only through search
or pagination, get crawled rarely. Traps: endless filter and sort combinations, calendars with endless
"next" links, internal links carrying session IDs or `utm_` tags, and broken relative links that keep
stacking the same folders. Strongest fix: stop making those links; then a robots.txt pattern; then 404 for nonsense
combinations. Shops: the filter decisions are in **produkto-shopping**.

## Indexing directives
- Read the `X-Robots-Tag` header as well as the `<meta name="robots">` and `googlebot` tags. The strictest
  wins.
- `noindex` on a page meant to rank: `Fix now`. A `noindex` in the raw HTML that a script removes later may
  never be noticed: Google can stop at the `noindex`.
- `nosnippet` or `max-snippet:0` also stops Google using the text in AI Overviews and AI Mode; raise it when
  it seems unintended. Search Console's settings also let a site opt out of Google's generative AI features: check
  that switch if AI visibility disappeared.
- Google Search ignores `noarchive` and `nocache` now, but Bing has read them as Copilot controls, so ask
  before removing them.
- Disallowed in robots.txt and `noindex` at the same time: the `noindex` is never seen. To get a page out,
  allow crawling until it drops, then decide about blocking.

## Search Console's Page indexing reasons
| Reason in the report | Likely cause | Next move |
|---|---|---|
| Crawled, currently not indexed | Google read the page and decided not to list it yet, usually because the page or its template adds little or repeats another | give it its own substance, merge it, or link to it more; requesting indexing again seldom changes anything |
| Discovered, currently not indexed | Google has the address on file but hasn't visited, often because many low-value URLs compete, the server is slow or few links point in | clear the endless URLs, speed up, add links; on a small site, start with links and how useful the page is |
| Duplicate without user-selected canonical | the page names no main version and Google picked a different URL | set a canonical, or give the page its own content |
| Duplicate, Google chose a different canonical | Google overruled the canonical, because links, the sitemap or redirects favour the other URL, or the two pages differ | open both in URL Inspection and make the signals agree |
| Alternate page with proper canonical tag | normal for variant and parameter URLs | nothing |
| Indexed, though blocked by robots.txt | Google lists it without being able to read it | want it listed: remove the block; want it gone: remove the block, then add `noindex` |
| Page indexed without content | Google received a blank page, typically a bot check or rendering that failed | `Fix now` for pages that matter |
| The noindex, blocked, redirect, 404, 5xx and 401/403 reasons | first ask whether each URL belongs in search; old redirects and deleted pages showing here is normal | |

Each reason exports up to 1,000 example URLs, so any share you work out from them is an estimate. After a
fix, Search Console's validation can take a couple of weeks.

## Canonicals
- One `<link rel="canonical">` in the `<head>`, absolute URL, pointing to itself unless the page is a true
  duplicate. HTTP `Link` headers only for files like PDFs, never both with different values.
- `Fix now`: several or conflicting canonicals on a template; a canonical pointing to a redirect, a 404, a
  noindexed or blocked URL; every page pointing to the home page; relative canonicals resolving to a
  staging host; JavaScript changing a canonical that's in the HTML.
- `Fix next`: missing on templates with many parameters; a canonical in the `<body>` (ignored).
- A page with both a canonical and a `noindex` sends mixed messages: choose one.
- Page 2, 3 and so on canonical to themselves, not to page 1. Don't add `rel=prev/next` (Google doesn't use
  it; leave it where it exists).
- Finally, make every signal point at the same address: the canonical, the sitemap, internal links,
  hreflang and redirects.

## Speed on a phone
- Field data first (Search Console's Core Web Vitals report, the top of PageSpeed Insights: real Chrome
  users over 28 days). Lab tests are for finding the cause. A low lab score with passing field data:
  leave it.
- Low-traffic pages have no field data of their own; PageSpeed Insights then shows the whole site. Say
  which you used. Never estimate field numbers.
- Usual causes. Slow main content (LCP): a main image loaded late or lazily, a slow server answer, CSS or
  fonts blocking the page. Slow response to taps (INP): heavy third-party scripts (reviews, chat, pop-ups,
  tracking), long script tasks. Layout jumping (CLS): images, embeds or banners that push content down because no space was kept for
  them.
- Templates with traffic and poor field data: `Fix next`. `Fix now` only if pages are close to
  unusable; indexing problems come first.
- A missing `<meta name="viewport">`: `Fix now`. A pop-up covering the content when someone lands on a
  phone: `Fix next`.

## Tools that no longer exist
Don't send owners to Search Console's URL Parameters tool, the old robots.txt Tester (now the robots.txt
report), the Mobile-Friendly Test or the crawl rate setting. Never use `site:` result counts as an index
count.
