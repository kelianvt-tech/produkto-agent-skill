# Technical fixes

Be precise about what each fix does. Some are well supported, some are cheap housekeeping.

## Crawlers (important)
If robots.txt blocks Googlebot, OAI-SearchBot / ChatGPT-User (ChatGPT), Claude-SearchBot
(Claude), or Bingbot, those assistants can't read the site's pages when they answer. That is a
real block and goes high on the plan. Shopify: robots.txt comes from `robots.txt.liquid` in the theme
(Online Store > Themes > Edit code). Blocking training crawlers (GPTBot, ClaudeBot, CCBot) is a choice and
doesn't stop answers.

A crawler user-agent fetch from this skill is a hint, not proof. Real crawlers are often recognised by
network address. If the site's domain runs through its own Cloudflare account, tell the owner to check
Security > Events for blocked AI crawlers.

## Indexing and text
- A noindex on the homepage or key pages keeps them out of search, and out of the AI answers built on it.
- Most AI crawlers don't run JavaScript: if key text only appears after scripts run, they may not see it.

## Product data (sites that sell products)
Read each focus product page's source for `application/ld+json` with `"@type": "Product"`: name, brand,
offers (price, priceCurrency, availability), and ideally gtin/mpn and aggregateRating. Most Shopify themes
include it. If it's missing or incomplete, recommend fixing it in the theme or with an SEO app. Say plainly
that it feeds Google Shopping and merchant listings; don't claim it alone gets a product recommended.

## Shopping feeds (sites that sell products; full method: produkto-shopping)
- **Google Merchant Center** (free listings): Google's shopping results, and the product data AI Overviews
  and AI Mode show. In Shopify: the Google & YouTube app.
- Shopify's **channel mapping** (help.shopify.com/manual/online-sales-channels/channel-mapping) fills
  missing product data (category, brand, GTIN) that sales channels need.

## Reviews
Pages that show reviews give AI something to quote. If a key page has no reviews visible, recommend showing them and
asking every recent customer (produkto-reviews). Never suggest fake reviews.

## llms.txt
A plain text file at /llms.txt describing the company and linking its main pages. It's cheap to add, but
there is no public proof that AI assistants use it to choose what to recommend: present it as low-cost housekeeping,
low on the plan. If missing, write a draft:
```
# <Company name>

> <one or two sentences: what the company sells, for whom, what makes it different, in its own words>

## Products or services
- [<Product or service>](<url>): <one line from the page>

## Guides
- [<Guide title>](<url>)

## Policies
- [Shipping](<url>) | [Returns](<url>)
```
On Shopify, serve it with a page template or an app; it can't be uploaded to the root directly.

The full check (firewalls, indexing, canonicals, speed, sitemaps, snapshots around a site change) is
produkto-site-health.

## Output: fixes/technical.md
Each issue: what's wrong, why it matters (honestly), exactly how to fix it in their platform.
