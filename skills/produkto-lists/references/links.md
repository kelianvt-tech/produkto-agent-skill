# The brand's own links and the gap against competitors

Fix the links the brand already earned before chasing new ones: a working redirect on a dead page is
the cheapest link there is.

## Free data
- **Google Search Console, Links report:** top linked pages, top linking sites, top linking text, and an
  export of sample and latest links. It is a sample, it may list links that are gone, and it doesn't say
  which are nofollow.
- **Search Console, Security & Manual actions:** check this before anything else.
- **Bing Webmaster Tools, Backlinks:** exportable, and it can compare the brand's linking sites with
  other domains, which is the free way to run the gap.
- **Unlinked mentions:** search `"<brand>" -site:<domain>` in a private window.
- **Status of a page:** open it, or `curl -I <address>`.
- A free public backlink checker shows a slice more; a paid link tool is faster if the owner already has
  one. Neither is required. Their authority scores are the vendor's estimate, not Google's: use them to
  sort at most, never as proof.

Write down each source, its date range and its limits. Count referring sites, not links: a partner that
links from every footer on its site is still just one site.

## Manual actions
- "Unnatural links to your site": fix that first. Get what you can taken down, then ask Google to look
  at the site again (a reconsideration request).
- "Unnatural links from your site": links the site sold or swapped. Add the sponsored mark or take them
  out, then ask for the same review.
- Neither, and no link scheme the brand built: skip disavowing entirely in this review.

## The profile
- Referring sites and the 12-month trend (only if a source shows history; otherwise "not checked").
- Of the top 30 to 50: how many are on topic, in the brand's language and market, real sites with readers.
- Link types: in-text editorial, reviews, directories, partner pages, profiles, forums, footers, images.
- Which pages earn links on their own (often tools, data, guides). That is what to make more of.
- Link text mix: brand, plain address, generic ("here"), topic phrases, exact commercial phrases ("best
  running shoes uk"), empty or image. There is no safe percentage; compare with competitors. A cluster
  of exact commercial phrases from blogs and guest posts usually means links were built: ask the owner.
- Buying a domain or business: compare its link text and topics with its history in the Internet
  Archive. Foreign-language casino or pharma link text on a clean-looking site means a spam past.

## Spikes and losses
- A spike: open a sample. Scrapers and junk directories (ignore), press coverage or a piece that spread
  (worth a thank-you to the people who linked), someone deliberately pointing junk at the brand (Google
  tends to discount that, so just keep watching), or bought links (a scheme: ask the owner).
- Lost links: removed, linking page gone, brand page redirected, or changed to nofollow. If an editorial
  link vanished in a site redesign, ask that site to fix it, naming the exact page and a working address.

## Link marks
- Outbound: every link the brand earns money from or pays for (affiliate, sponsored, partner) should be
  marked `rel="sponsored"`.
- Links to casino, pill or loan sites in the footer or in old posts that nobody added on purpose point to a
  break-in. Deal with it as a security issue before anything else: **produkto-site-health**.

## Reclaim list
- Match every linked-to page with its status: error (404 or 410), a page that looks empty, redirect
  chains with more than one hop, loops.
- Each dead page gets one redirect (a 301, the permanent kind) to the closest live page. Not everything
  to the homepage: Google can treat an unrelated redirect as a dead page and the value is lost.
- Sort by how many sites link to each dead page. Many after a site move: do first.
- The owner (or their developer) makes redirect changes.

**If the brand sells products online:** discontinued product pages are the usual dead targets. Redirect
each to its replacement or the nearest category page. Shopify and most store platforms have a URL
redirects setting in the admin.

## The risk call
- Each questionable site: ignore (noise), watch, or remove.
- A disavow only with a manual action, or a scheme the brand built (paid links without marks, private
  blog networks, large-scale swaps) that can't be removed. First write to those sites asking them to take
  the links down, and keep copies of the emails.
- The file: plain text, one address or `domain:example.com` per line, `#` for notes. Upload it on Google's
  disavow page in Search Console; each upload overwrites the previous file and takes weeks to count.
  Google itself calls the tool advanced and warns that misuse can do harm.
- Don't disavow ordinary or harmless links as a precaution, and never upload a tool's whole "toxic" list.

## The gap
- Pick 3 to 5 competitors that rank or get named for the brand's buyer questions (not only business rivals).
- Find sites linking to 2 or more of them and not to the brand (Bing Webmaster Tools' comparison, or a
  search for each competitor's name excluding its own site).
- Sort each by why it links: review or list, partner or integration, customer story, resource page,
  news, data citation, community thread, directory, sponsorship. Drop paid placements and link networks.
- Note which competitor pages attract the most links and what makes people link to them: that is a
  brief for **produkto-content-plan**.

## Openings (realistic only)
For each: target page, who to contact and where you found them, why they'd say yes, effort.
- Pages that name the brand without linking: a short, polite ask.
- Partners, suppliers, stockists, associations, customers with case-study pages: real relationships only.
- Curated resource pages in the brand's field, when the brand has something worth listing.
- Original data: a survey or dataset with one clear finding, for journalists and newsletters on the topic.
- On-topic pages with a dead outbound link where something like the brand's page once sat (the Internet
  Archive shows what it was): offer the brand's page in its place.

Drafts follow the pitch rules in `pitches.md`: no links in the first email (name the page by its title
and send the address once they reply). Never: links bought to pass ranking, link networks, mass swaps,
guest posts sold as "dofollow", links slipped into old posts, automated outreach.

## links.md
```
# Links review: <domain>, <date>
What I found / What matters most / What to do first: <one line each>
## Data used (source, date range, limits)
## Manual actions
## Profile (referring sites, relevance, link types, link text mix, top linked pages)
## Risk verdict (no action | look closer | clean up and ask for reconsideration); disavow: <yes for these, why | no>
## Reclaim list
| Dead page | Sites linking | Redirect to | Priority |
## Gap against competitors
## Openings, in order (with draft asks)
## What I could not check
## Next
```
