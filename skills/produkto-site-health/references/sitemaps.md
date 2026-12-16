# Sitemaps

A sitemap is a list of the URLs the brand wants found. It helps search engines discover pages and hints
which version is the preferred one; it never forces a page into the index. On a small site with good
internal links, a sitemap is rarely why pages are missing, so keep sitemap fixes in proportion.

## 1. Find all of them
- Read the `Sitemap:` lines in each host's robots.txt. There can be several, anywhere in the file, and
  they can point at another host.
- Ask which sitemaps were added in Search Console and in Bing Webmaster Tools.
- Try the usual addresses: `/sitemap.xml`, `/sitemap_index.xml`, `/wp-sitemap.xml`. Shopify builds
  `/sitemap.xml` on its own.
- Look for leftovers: a file from an old plugin or an old domain that still loads or is still listed in
  Search Console. Two tools both generating sitemaps (a plugin and the platform's built-in one) usually
  means duplicates: `Fix next`.

## 2. Is each file sound
- It loads straight away with status 200 and an XML content type. A site that returns its ordinary HTML
  page with a 200 at the sitemap address: `Fix now`.
- robots.txt doesn't block it. A `noindex` header on the file itself does no harm.
- It parses as XML, in UTF-8, using the sitemaps.org/schemas/sitemap/0.9 namespace, with every `&` in a
  URL escaped as `&amp;` (URLs with parameters break this most often).
- Each file holds at most 50,000 URLs and stays under 50 MB before compression; each URL shorter than 2,048 characters.
  An index file points to child sitemaps and stays one level deep.
- Every URL is complete (protocol included) and on the host and protocol the file itself uses. A file
  placed in `/blog/` is only trusted for `/blog/` addresses, unless the owner adds it in Search Console.
- `lastmod` follows the W3C date format: `2026-12-01`, optionally with a time and time zone.

## 3. Is each listed URL one that belongs
Check all of them, or on a big site at least 1,000 spread over every child file. Each one:
- answers 200 itself (if it redirects, list where it ends up; if it errors, take it out or repair the page)
- has no `noindex` and isn't blocked by robots.txt
- has a canonical naming itself, written exactly the same way (protocol, host, slash, capitals)
- isn't a filter, sort, search, session, tracking or staging address

How bad: a handful of strays from normal publishing is `Worth doing`. When an entire template or one
child file is wrong (for instance every entry on `http://`, which is one setting in the generator),
that's `Fix next`. A sitemap made mostly of redirects, noindexed pages, test-site URLs or another site's pages is `Fix now`.
Always say which generator setting or plugin option to change, as well as listing the bad URLs.

## 4. What it leaves out
List the indexable, self-canonical pages that answer 200 and are linked from the site but aren't in any
sitemap, by template. The usual reasons: kinds of page the generator ignores (landing pages, help
articles), a separate app on a subdomain, a generator capped at some number. The reverse case, URLs only
the sitemap knows about with no links pointing in, are orphan pages: list them for
**produkto-page-review**. A sitemap doesn't replace links.

## 5. Can the dates be believed
Take 10-20 entries and compare each `lastmod` with when that page's content last really changed. Bad
signs: one identical date on everything; a date equal to when the file was built; dates that jump when
only a footer or a block of related posts moved; dates that haven't happened yet. A missing `lastmod`
beats a misleading one: adding real dates is `Worth doing`, correcting wrong dates across a template is
`Fix next`. The fix belongs in the generator: use the content's last real edit, not the deploy time.
Search engines don't use `priority` or `changefreq`; leave whatever is there and spend no time on it.

## 6. Three numbers per section
For each section: URLs in its sitemap; indexable URLs reachable by following links; URLs Google has
indexed (Search Console's Page indexing, with the filter set to that sitemap). Separate sitemaps per
section are what make this split possible.
- Many more in the sitemap than reachable by links: old entries, or orphans.
- Many more reachable than listed: the sitemap is incomplete.
- The first two match but far fewer are indexed: the sitemap isn't the issue. Go to the indexing
  reasons in `indexing.md`.
With no Search Console access, write "not checked" for the third number.

## 7. Is it submitted and read
- Each host's robots.txt names the sitemap index with a full URL.
- In Search Console: status Success, a believable number of discovered URLs, a recent date for when it
  was last read. In Bing Webmaster Tools: submitted, and read lately.
- "Couldn't fetch" just after adding a sitemap often only means Google hasn't got to it. If it is still
  there days later, check the file's status, any redirect and the firewall.
- Google's old ping address for sitemaps no longer exists. IndexNow lets Bing and the other engines that
  use it hear about new, changed and deleted URLs straight away; Google doesn't use it.
- Take out submissions left over from old plugins or domains. Right after a domain move, keeping the old
  one listed for a while is on purpose.

## 8. Extra kinds, only when they earn it
Image sitemaps (Google now reads only `<image:loc>` inside `<image:image>`; worth it when images load by
script or live on a separate host); video sitemaps only for pages built around a video; news sitemaps only
for publishers in Google News; hreflang inside sitemaps only as the site's single method, planned with
**produkto-international**.

## 9. Building a clean one
For an owner who generates their own: a URL goes in only when it answers 200, is indexable, names itself
as canonical, isn't blocked and is meant for search. Group by section under one index file, keep each file
far below the limits so growth won't break it, take `lastmod` from the content's real edit date, leave out
`priority` and `changefreq`, and rebuild the files whenever a page is published, deleted, redirected or
set to noindex. The index is a `<sitemapindex>` element holding one `<sitemap>` with a `<loc>` (and an
optional `<lastmod>`) per child file; each child is a `<urlset>` holding one `<url>` with a `<loc>` and a
`<lastmod>` per page, both using the namespace from check 2.
