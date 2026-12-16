---
name: produkto-shopping
description: Gets a brand's products shown in ChatGPT shopping, Google (Merchant Center and free listings, AI Overviews, AI Mode) and Perplexity with the right price, stock and seller, by checking the routes in, the product feed, product and collection pages, filter and variant URLs and out-of-stock handling. Also checks and writes the structured data (Organization, Product, Article) and image fixes any brand's pages need. Use when someone asks "why aren't our products in ChatGPT shopping", "ChatGPT has the wrong price for us", "are we in Google Shopping", "check our product schema", "fix our structured data", "write alt text", "should filter pages be indexed" or "set up Merchant Center".
---

# Produkto shopping

Two jobs in one skill. For a brand that sells products online: make sure AI shopping answers and
Google's shopping results can find each product and show it with the right price, stock and seller.
For any brand: make sure the structured data and images on its pages say exactly what the pages say.

**Read this first, and tell the owner.** Appearing in a shopping result needs correct data: a feed that is
connected, prices and stock that match the site, identifiers that match the same product elsewhere. Being
the product an assistant *recommends* is a different question, and it depends mostly on what other sites
say about the product: the "best X" lists, reviews, videos and threads the assistant reads. This skill
does the first job. For the second, run **produkto-lists** and **produkto-reviews**. Clean data makes a
product eligible to be shown correctly; it does not make it the pick.

## When to use it / not

Use it for: feeds and Merchant Center, ChatGPT and Perplexity shopping routes, wrong prices or sellers in
AI answers, product and collection pages, filter, sort and variant URLs, sold-out products, Product /
Organization / Article markup, rich result errors, alt text, image size and the main image.

Not for:
- getting onto the lists and pages that recommend products: **produkto-lists**
- review sites and getting more honest reviews: **produkto-reviews**
- crawlers blocked, pages not indexed, canonicals, sitemaps, speed outside images: **produkto-site-health**
- writing or rewriting a page's text: **produkto-writer**, or **produkto-page-review** for an existing page
- country and currency versions of the shop: **produkto-international**
- what AI gets wrong about the brand itself (not a product): **produkto-brand-facts**

## What you need

**Required:** the site address. If the brand sells online: the countries and currencies it sells in, and
which products matter most (best sellers, or the owner's guess, written down as a guess).

**Helpful:** read-only Merchant Center access (Diagnostics, product issues), a feed or catalog export
(Shopify: Products > Export), Search Console (Merchant listings, Product snippets and other Shopping and
Enhancement reports), the platform and any apps that add markup or feeds, the shipping and returns policy.

**With no access to anything:** everything below still works from public pages. Read product pages and
their source with your web tools, run the free validators on public URLs (Rich Results Test, Schema
Markup Validator at validator.schema.org, PageSpeed Insights), and give the owner a paste file to run the
shopping questions in ChatGPT, Perplexity and Google AI Mode in a private window. Say in the report what
you could not see (Merchant Center, the feed itself) and what would confirm it.

If the entry skill already ran, reuse `produkto/<domain>/store.json` (brand and catalog), `questions.md`,
`answers.jsonl` and `site-check.md` instead of redoing that work. If they don't exist, read the homepage
and 5-10 product pages yourself and say you did a short version.

## Ground rules

1. **The same price and the same stock status in every place.** The feed, the product page, the markup
   and checkout agree, in one currency, on the same day. A mismatch is the first thing to fix.
2. **Never invent a value.** No made-up GTIN (the barcode number), rating, return window, price or
   material. A missing value becomes `[ask: ...]` for the owner. No fake or paid reviews, no made-up
   "was" prices, nothing hidden on a page for AI to read.
3. **Markup describes the visible page.** Every value in the structured data is also shown on the page,
   unchanged. Markup is not a ranking switch and valid markup does not guarantee a rich result.
4. **Files only.** You write drafts and fix lists. You never change the live feed, theme, Merchant Center,
   robots.txt or checkout. The owner applies each change.
5. **Check current docs before stating how a programme works.** Shopping routes into AI apps change often.
   Write the date you checked and the page you read. If the docs are unclear, say "not checked".
6. **Report rates, not single runs.** Shopping answers change between runs, days and countries. Ask each
   question 2-3 times before saying a product "shows" or "doesn't".
7. No em dashes, no promises of results, plain words (explain a term the first time).

## Steps

**If the brand sells products online, do steps 1-10. Every brand does steps 11-13.**

1. **Pick the products.** From `store.json` or the catalog, take 10-30 products that earn the money,
   spread across product types. Mark 5-10 as the main ones. For each, note the live price and stock you
   see today, with the date.

2. **Map the routes in.** For each assistant, write a status: connected, pending, not started, not
   eligible, not checked. Follow `references/routes.md` (Google Merchant Center and free listings, ChatGPT
   through Shopify and through OpenAI's own merchant onboarding, the open web, Perplexity, Microsoft
   Copilot), with the Shopify route and the route for other platforms side by side.

3. **Write the shopping questions and the paste file.** 20-30 questions phrased the way a real buyer would type
   them, each linked to the product that should come up: "best <product> for <use> under <price>", attribute questions
   ("<product> that works with <device>", "<product> for <situation>"), gift questions with a budget,
   "<product A> vs <product B>" with generic names, "is <product> worth it", "where to buy <product>".
   Prices carry the store's currency symbol. Reuse `questions.md` where it fits. Write
   `produkto/<domain>/shopping/paste-pack.md` with the log columns from `references/routes.md` (product
   card shown, the brand's product shown and where, price shown vs real price, which seller the card
   links to, stock and rating shown, other products, sources, sponsored or not).

4. **Read the baseline.** Use your own web search for a first pass, then read what the owner pastes back.
   Work out, per assistant: how often the brand's product appears, how often the price is right when it
   does, how often the card links to the brand's own store rather than a marketplace or reseller, and
   which competitor products appear most. Keep counts beside every rate ("3 of 12 runs").

5. **Check the feed.** Work from the feed export or Merchant Center issues, or, without either, from what
   the product pages and their markup state. Use the field checklist in `references/feed-and-pages.md`:
   stable IDs, identifiers, titles, descriptions, price and sale price, availability and how often it
   refreshes, shipping and returns, variants, images, extra attributes, ratings. Label each finding
   `Fix now`, `Fix next`, `Worth doing` or `Leave it`, with example products.

6. **Check that each main product page states what the feed states.** Price, stock, variants, a specs
   table, compatibility, sizing, who it is for and who should pick something else, what is in the box,
   warranty, shipping and returns, in the page's HTML text (not only in images, PDFs or content loaded
   after a click). Check the page source for price and stock that only appear after scripts run. List the
   facts that are missing as `[ask: ...]` and hand the text work to **produkto-writer**. This makes sure the
   page states the facts AI needs; it is not what gets the product recommended.

7. **Collection and category pages.** For most generic searches a collection page is what ranks, so check
   these before product pages. Follow `references/catalog-urls.md`: a title and heading in the words
   people search, a short intro that helps choose, products as plain links in the HTML, breadcrumbs,
   empty or near-empty collections, collections that overlap.

8. **Filter, sort, search and page URLs.** Click through the shop as a customer and write down every URL
   the filters, sort options, internal search and page numbers create. Decide per filter: index, crawl
   but don't index, or keep out of the crawl. Index a filter page only when Search Console or the owner
   shows people search that combination and enough products sit behind it. Rules and examples are in
   `references/catalog-urls.md`. Draft robots.txt lines; never ship them, and test each pattern against
   real URLs first.

9. **Variants and sold-out products.** Decide one URL with a selector versus separate URLs per variant
   (separate only when people search a variant by name). Check each variant link opens with the right
   image, price and stock. For sold-out and discontinued products, apply the decision table in
   `references/catalog-urls.md`: keep temporarily sold-out pages live and marked, redirect discontinued
   products only to a close successor, never wholesale to the homepage.

10. **Seller standing and wrong details.** For own-brand products, make it obvious the store is the
    official source (same brand name everywhere, an About page, "official store" where true). If the
    brand isn't the cheapest, check the page says why (bundle, warranty, shipping, returns). For every
    wrong detail from step 4 (price, stock, spec, seller), find its source: a feed that updates too slowly,
    a cached copy of an old page, a marketplace or reseller listing, an old article that still quotes the
    launch price, a variant that was dropped but is still in the feed. Write the fix at that source. Corrections to other people's pages go
    to **produkto-lists**. Checkout inside AI apps: note whether the store is eligible and leave it as
    `Worth doing` at most, after the feed is clean.

11. **Structured data, any brand.** Inventory what each page template already outputs (view the source,
    search for `application/ld+json`, `itemscope`, `typeof=`), including duplicates from apps or plugins.
    Pick types by what each page really is, using `references/markup.md`: Organization and WebSite on the
    home page, Product with Offer on pages that sell, Article or BlogPosting with a real author on guides,
    BreadcrumbList, and FAQ only where Google's search gallery still supports it for that site (today it
    mostly doesn't, so don't add it for Google). Write one JSON-LD block per template with `[ask: ...]`
    for values you don't have.

12. **Validate.** Run each template's live URL through the Rich Results Test (eligibility for Google's
    features, after rendering) and the Schema Markup Validator (valid schema.org). Then the draft JSON-LD
    in code mode in both. Read Search Console's Shopping and Enhancement reports if available. Note the
    common defects listed in `references/markup.md`.

13. **Images, any brand.** For the home page, the main product or service pages and one guide, follow
    `references/images.md`: what each image's job is and the alt text it needs, file names for new
    uploads, sizes against how big the image is shown, the main (largest) image above the fold and how it
    loads, width and height set, the share preview image, and for products the main shot and one image set
    per variant. Read PageSpeed Insights on a phone for the templates that carry the most images. Write
    an alt-text batch the owner can paste.

## With DataForSEO (optional, paid)

The owner pays DataForSEO per call, so follow the cost rules in `../produkto-agent/references/dataforseo.md` first (say the cost, wait for a
yes, log every call). Use the helper `../produkto-agent/scripts/dfs.py`.
- **Shopping questions in every app:** ChatGPT and Gemini as people see them, Google AI Mode and AI
  Overviews, 2 to 3 runs each, to see which products show, at what price and from which seller. Record
  price and seller per answer.

## What you hand back

All in `produkto/<domain>/shopping/` (create it):

- `shopping.md`: three lines at the top (what I found, what matters most, what to do first); routes in,
  one line per assistant with status and the date the docs were read; the baseline table (assistant,
  question group, appearance, price right, own-store link, leading competitor, with counts); wrong details
  seen and their likely source; the fix list in order with a label, example URLs and how the owner will
  know it worked; "Leave it" items; what you could not check. Skip the shopping parts for a brand that
  doesn't sell online and say so.
- `paste-pack.md`: the shopping questions and how to paste answers back.
- `feed-fixes.md` (stores only): feed and page findings grouped by field, then catalog URL decisions
  (collections, filters, variants, sold-out).
- `markup/<template>.md`: one per template, the problems found, the JSON-LD to paste, where each value
  comes from, the `[ask: ...]` items, what to switch off, and the validation checklist.
- `images.md`: page-level findings (main image, total weight, share image), fixes in order, then the
  alt-text batch (`file | job | current alt | new alt`).
- End `shopping.md` with **Next**: usually **produkto-lists** for the pages that pick products instead of
  this brand, **produkto-reviews** if products show few or no reviews, **produkto-site-health** if pages
  were blocked, not indexed or rendered empty.

## Stop and ask the owner if

- Feed and site disagree on price for many products. Report that before anything else.
- Merchant Center shows a suspended account. Only the owner can fix the cause and ask for review; don't
  promise it comes back.
- They want invented GTINs, review stars on the brand's own business, fake or gated reviews, made-up
  reference prices or hidden text aimed at AI. Refuse and say why.
- A value the markup or feed needs isn't stated anywhere (return window, GTIN, material).
- Products are regulated (supplements, medical devices, alcohol, weapons) and AI answers make safety or
  health claims about them. That's beyond a shopping fix: tell the owner.
- You can't see an image that needs alt text. Don't guess from the file name.
- A fix would rename or move images or URLs that already get search traffic. Flag the risk and propose
  redirects first.
