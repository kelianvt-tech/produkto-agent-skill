# Collections, filters, variants and sold-out products

## The controls, and what each one really does
- **robots.txt Disallow** stops crawling. A URL already in Google stays there (shown without content),
  and a `noindex` on a blocked page is never read.
- **noindex** (a tag asking search engines not to list the page) only works if the page can be crawled.
- **canonical** (the address Google treats as the main one) is a hint. Google may pick another URL if
  links, sitemaps and redirects point elsewhere.
- **Not making the link at all** (a filter applied by script or after a `#`) is the strongest way to keep
  a URL out of the crawl.

If you want Google to read a page's `noindex`, don't block that page in robots.txt. The old URL
Parameters setting in Search Console no longer exists, so parameters are handled on the site itself.

## Start with a page-type map
For each type (home, collection, sub-collection, filtered, sorted, page 2+, product, variant, internal
search, brand, blog, cart, account) write: how its URLs look, roughly how many exist (use the sitemap,
Search Console's Page indexing export or a click-through), should it be indexed, is it. The gaps drive the rest.
Far more known URLs than products plus collections means filters and parameters are multiplying URLs.

## Collection pages
- Title and H1 (the main heading) in the words shoppers search ("Women's insulated jackets", not
  "Collection 7").
- A short intro near the top (who it's for, how to choose), and any longer buying advice under the
  product grid or in a separate guide linked from it. A wall of text above the products: move it down.
- Products present in the HTML as plain `<a href>` links, not loaded only after a scroll or click.
- Breadcrumbs, links to sub-collections and to the filter pages picked for indexing, key collections
  within about three clicks of the home page.
- Empty collection: `noindex` while empty. One or two products: usually merge into the parent. Dead for
  good: 301 (a permanent redirect) to the parent.
- Two collections with the same job ("Sale" and "Clearance"): merge, or choose one and canonical the other.
- **Shopify:** products also live at `/collections/<c>/products/<p>`, canonicalised to `/products/<p>`.
  Leave that default; the useful fix is a theme that links straight to `/products/` URLs.

## Filters
For each filter, record how it builds URLs (query parameter, path, `#`) and decide:
- **Index:** single filters (sometimes two) that people search and that have enough products, usually
  brand + category, or a colour, material or style ("linen duvet cover"). Each gets a clean stable URL, a
  canonical to itself, its own title, heading and intro, and a link from the collection page. Proof of
  demand comes from Search Console queries or the owner, never a guess.
- **Keep out of the crawl:** most sizes, price bands, ratings, "in stock only" switches, and any mix of
  several selected values. Best: don't output crawlable links for them. Next: robots.txt patterns. Weakest: canonical to
  the unfiltered collection.
- Already indexed at scale: add `noindex` first, wait for Google to recrawl, only then block crawling.
- A combination with no products returns 404, not an empty page with a 200. Parameters always in one
  order, never repeated.
- Large shop where Search Console's Crawl stats show most requests going to filter URLs: `Fix now`. On a small
  shop with only some hundreds of filter URLs: `Leave it`.

Example patterns to adapt to the shop's real parameter names, each tested against real URLs with a
robots.txt parser before anyone ships it:
```
# keep price and sort combinations out of the crawl
Disallow: /*?*price=
Disallow: /*?*sort_by=
```

## Sort, view, tracking and session parameters
Sorting, view and page-size parameters, `utm_` tags and ad click IDs all point their canonical at the
plain URL, and the shop's own links never use them. Internal links to parameter versions: `Fix next`. Session IDs in URLs: `Fix now`.

## Internal search pages
`/search?q=` results stay out of the index and out of the crawl, and the site doesn't link to them. If
Search Console shows `/search` URLs indexed (spammers inject searches to do this), add `noindex` and wait
for them to leave the index before blocking the path. Searches with real demand deserve a proper collection instead.

## Page 2 and beyond
Each page has its own URL, a canonical to itself (not to page 1) and a plain link to the next page.
"Load more" and infinite scroll need real page URLs behind them. If page 2 and later point their
canonical at page 1: `Fix next`. If some products can only be reached by script and aren't in the
sitemap: `Fix now`.

## Variants
- **One URL with a selector** when variants only differ by size or colour and nobody searches them by
  name. The base URL is the canonical, but each variant still gets a link (`?variant=` or `?color=`) that
  opens with the right image, price and stock.
- **Separate URLs** when people search the variant by name, such as a named colour, a storage size or a
  model year. Then every one has its own text, title and a canonical to itself.
- Markup: `ProductGroup` with `productGroupID`, `variesBy` and `hasVariant`, or each variant pointing to
  it with `isVariantOf`.
- Separate variant URLs that differ only by a swatch, each canonical to itself: `Fix next`. Variant links
  that open on the default variant's photo and price whatever was chosen: `Fix next`.

## Sold-out and discontinued products
| Situation | Do this |
|---|---|
| Temporarily sold out | Keep the URL live (200), set availability to out of stock, back order or pre-order, point to similar products and offer an email when it's back. Keep it live and indexed. |
| Seasonal, restocked each year | Keep the URL all year. |
| Discontinued, replaced by a newer model | 301 to the newer model. |
| Discontinued, but other sites link to it or it gets visits | Leave a page up explaining it's discontinued, links to alternatives, availability set to discontinued; or 301 to the closest collection. |
| Discontinued, no successor, no links | 404 or 410 is fine. |
| Many old products sent to the home page | `Fix next`: Google usually treats these as soft 404s (pages that look missing). |

Take discontinued items out of the feed, or mark them, so shopping results stop showing them.

## Countries and currencies
Every country or currency version should have a URL of its own that crawlers can reach, with one
currency in both page and markup.
Switching currency or redirecting by visitor IP on one URL hides the other versions from crawlers, which
mostly fetch from US addresses. Hand the setup to **produkto-international**. In Merchant Center, set up
products and shipping for each target country in its own currency.
