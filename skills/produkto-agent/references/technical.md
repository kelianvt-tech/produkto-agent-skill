# Technical fixes

Be precise about what each fix does. Some are well supported, some are cheap housekeeping.

## Crawlers (important)
If robots.txt blocks OAI-SearchBot / ChatGPT-User (ChatGPT), PerplexityBot (Perplexity), Claude-SearchBot
(Claude), Googlebot or Bingbot, those assistants can't read the store's pages when they answer. That is a
real block and goes high on the plan. Shopify: robots.txt comes from `robots.txt.liquid` in the theme
(Online Store > Themes > Edit code). Blocking training crawlers (GPTBot, ClaudeBot, CCBot) is a choice and
doesn't stop answers.

Bot protection can't be tested from outside. If the store's domain runs through its own Cloudflare
account, tell the owner to check Security > Events for blocked AI crawlers.

## Indexing and text
- A noindex on the homepage or product pages keeps them out of search, and out of the AI answers built on it.
- Most AI crawlers don't run JavaScript: if key text only appears after scripts run, they may not see it.

## Product data
Read each focus product page's source for `application/ld+json` with `"@type": "Product"`: name, brand,
offers (price, priceCurrency, availability), and ideally gtin/mpn and aggregateRating. Most Shopify themes
include it. If it's missing or incomplete, recommend fixing it in the theme or with an SEO app. Say plainly
that it feeds Google Shopping and merchant listings; don't claim it alone gets a product recommended.

## Shopping feeds
- **Google Merchant Center** (free listings): Google's shopping results, and the product data AI Overviews
  and AI Mode show. In Shopify: the Google & YouTube app.
- Shopify's **channel mapping** (help.shopify.com/manual/online-sales-channels/channel-mapping) fills
  missing product data (category, brand, GTIN) that sales channels need.

## Reviews
Pages that show reviews give AI something to quote. If a focus page has no reviews visible, recommend a
review app and asking recent buyers. Never suggest fake reviews.

## llms.txt
A plain text file at /llms.txt describing the store and linking its main pages. It's cheap to add, but
there is no public proof that AI assistants use it to pick products: present it as low-cost housekeeping,
low on the plan. If missing, write a draft:
```
# <Store name>

> <one or two sentences: what the store sells, for whom, what makes it different, in its own words>

## Products
- [<Product>](<url>): <one line from the page>

## Guides
- [<Guide title>](<url>)

## Policies
- [Shipping](<url>) | [Returns](<url>)
```
In Shopify, serve it with a page template or an app; it can't be uploaded to the root directly.

## Output: fixes/technical.md
Each issue: what's wrong, why it matters (honestly), exactly how to fix it in their platform.
