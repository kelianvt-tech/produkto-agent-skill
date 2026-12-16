# Routes into AI shopping answers

These programmes change often. For each one, open the platform's own current help page before writing a
status, and put the date and the page in `shopping.md`. If you can't confirm how a route works today,
write "not checked" and say what would confirm it.

## Google: Merchant Center and free listings
Google's shopping results, the Shopping tab, and the product cards in AI Overviews, AI Mode and Gemini
draw on Merchant Center product data. Free listings show products there without paying for ads.

Check:
- A Merchant Center account exists, the website is verified and claimed, and products are approved for
  free listings in each country the brand sells to.
- Shipping and return policies are set at account level, in each country's currency.
- Diagnostics: price or availability mismatches, missing identifiers, image problems, policy
  disapprovals. Anything on a main product is `Fix now`.
- A misrepresentation suspension: the usual causes are no visible contact details, no shipping or returns
  page, or claims on the site with nothing to support them. Only the owner can ask for review.
- Links from free listings get an `srsltid=` parameter. Those URLs need a canonical (the address Google
  treats as the main one) to the clean URL, and the shop must not error on unknown parameters.
- Shops with physical locations: local inventory linked to the Business Profile.

How products get in:
- **Shopify:** the Google & YouTube app sends the catalog. Shopify's channel mapping
  (help.shopify.com/manual/online-sales-channels/channel-mapping) fills product category, brand and GTIN
  that channels ask for.
- **Other platforms:** a feed file or scheduled fetch (a spreadsheet, XML or the platform's own Google
  plugin), or Merchant Center reading the product markup on the site. Whichever source, compare its price
  and stock with the live page for 5 products.

## ChatGPT
Two ways in, plus the open web.
- **Shopify stores:** product data reaches ChatGPT through Shopify's own catalog connection. Check the
  store's current eligibility and settings in the Shopify admin and in Shopify's help pages, and what it
  shares. Don't assume a store is connected because it's on Shopify.
- **Other platforms and direct onboarding:** OpenAI takes product feeds from approved merchants. Read
  developers.openai.com/commerce for the current application steps and feed fields. Other marketplaces
  that partner with OpenAI (Etsy, for example) have their own routes: check their help pages.
- **The open web:** ChatGPT also reads pages directly, so OAI-SearchBot must be able to fetch product
  pages (robots.txt and the firewall). Check with **produkto-site-health**.
- OpenAI's documentation lists what it weighs when choosing a merchant, among them stock, price, quality,
  and whether this seller is the maker or the main seller. Good data won't rescue a reseller that is
  pricier than the brand itself.
- ChatGPT can show sponsored products. Keep sponsored and unpaid appearances apart in the log.

## Perplexity
Perplexity offers shopping answers and has had a programme for merchants. Read its current help and
merchant pages for who qualifies and how to send product data. Its crawler, PerplexityBot, also needs
access to the product pages.

## Microsoft Copilot
Copilot shopping results come through Microsoft Merchant Center. Check only if the brand's buyers use
Copilot or Bing. Bing Webmaster Tools is free and worth having either way.

## Checkout inside AI apps
Google and OpenAI both have programmes for buying without leaving the assistant, limited to some
countries and merchants and still changing. Record eligible / not eligible / not checked. Recommend it
only once the feed is clean and the business can handle orders, refunds and returns arriving that way.
Never touch the live checkout.

## Log columns for the paste file
One row per run:

| Date | Assistant | Country | Question | Product cards shown? | Our product shown? Position | Price shown | Real price today | Seller the card links to | Stock shown | Rating shown | Other products shown | Sources cited | Sponsored? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

How to run each question: use a private window, signed out (or with memory switched off), with the
location set to where the store sells, 2-3 times on one day. Screenshot each product card. On that same
day, note the real price from the store's own product page.

Rates to work out per assistant and question group, always with counts:
- appearance: runs showing our product / all runs
- price right: cards with the right price / cards showing our product
- own store: cards linking to our store / cards showing our product
- each competitor's appearance

Repeat with the same questions, assistants and country once a month and after big feed changes. Count a
change as real once two monthly checks in a row show it. Tracking over time belongs to
**produkto-results**.
