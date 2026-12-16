# Structured data: types, rules, examples, checks

Structured data (JSON-LD, the block of facts in a page's source that machines read) describes what a page
shows. It helps search engines and AI systems identify the brand, its products and its authors. It is not
a ranking boost, and valid markup only means a page *can* get a rich result.

## Rules
- Every value in the markup must also be shown on the page, identically. Marking up things visitors
  can't see, or that aren't true, can cost the site its rich results.
- One `<script type="application/ld+json">` per page with an `@graph` list, entities joined by `@id`.
  Two apps each printing their own Organization or Product is a defect: pick one source, switch off the
  other.
- Stable `@id`s: `https://brand.com/#organization` and `https://brand.com/#website` on every page,
  `<page URL>#product`, `#article`, `#person` for the page's own entity.
- The most specific true type (`BlogPosting` rather than `CreativeWork`), never a flattering one.
- Values come from the CMS or theme fields, not typed in, so price, stock and dates stay true.
- In the HTML the server sends, where possible. Google reads markup added by scripts, but its docs warn
  this makes Product crawling for Shopping slower and less reliable, and many other crawlers don't run
  scripts at all.
- Required properties missing = not eligible. Recommended ones missing = still eligible: add them only
  when the true value exists.
- No review stars for the brand's own business on its own site (Organization or LocalBusiness), including
  stars pulled in from a review widget. Ratings on a product must come from genuine reviews that the same page displays.
- `sameAs` lists only profiles the brand controls (LinkedIn, Instagram, YouTube, Wikidata, Crunchbase),
  never review sites or other companies.

## Types by page
| Page | Type | Must have (Google) | Add when true |
|---|---|---|---|
| Home | `Organization` (or a specific subtype such as `OnlineStore`) + `WebSite` | nothing required | name, url, logo (square, at least 112 px), sameAs, legalName, address, contactPoint, VAT or other IDs; WebSite name and alternateName set the site name shown in results |
| Product the brand sells | `Product` + `Offer` | name, image, offers with price and priceCurrency | availability, itemCondition, brand, sku, gtin or mpn, shippingDetails, hasMerchantReturnPolicy, real aggregateRating or review |
| Product family | `ProductGroup` | | productGroupID, variesBy, hasVariant (or isVariantOf on each variant) |
| Product reviewed, not sold | `Product` | name, and at least one of offers, review or aggregateRating | positiveNotes and negativeNotes (two or more each) on editorial reviews |
| Guide, blog post | `Article` / `BlogPosting` | nothing required | headline, image (16:9, 4:3, 1:1), datePublished, dateModified, author as a Person with name and url |
| Any page with a trail | `BreadcrumbList` | each ListItem with position, name and item (the last one can skip item) | matches the visible trail |
| Author page | `ProfilePage` with a `Person` | mainEntity with name | sameAs, image, description |
| Software or app | `SoftwareApplication` | name, offers.price (use 0 for free), plus a review or aggregateRating to show a rich result | applicationCategory, operatingSystem |
| Video page | `VideoObject` | name, thumbnailUrl, uploadDate | contentUrl or embedUrl, description, duration |
| Shop location | the most specific `LocalBusiness` type | name, address | geo, telephone, openingHoursSpecification |

Store-wide defaults: one returns policy on the Organization through `hasMerchantReturnPolicy`, one
shipping setup through `hasShippingService`. A product's own markup wins over those defaults, and the
settings in Merchant Center or Search Console win over all markup. When those settings exist, the markup must agree with them.

## Features Google has retired or limited
Google's search gallery (developers.google.com/search/docs/appearance/structured-data/search-gallery) is
the current list: read it before promising any rich result. At the time of writing:
- **FAQ:** Google has stopped showing FAQ rich results. Don't add `FAQPage` for Google. Existing
  FAQ markup does no harm and other systems may read it, so leave it. Write the questions and answers as
  visible text for people.
- **HowTo** rich results: gone.
- **Sitelinks search box** (`SearchAction`): gone. Leave it if present.
- Several other types (course info, fact checks, estimated salary, special announcements, vehicle
  listings, practice problems) were phased out. Check the gallery for each.
- Breadcrumbs still appear on desktop results; still worth adding.

## Example: home page
```json
<script type="application/ld+json">
{"@graph": [
  {"@id": "https://northfieldgoods.com/#organization", "@type": "Organization",
   "name": "Northfield Goods", "url": "https://northfieldgoods.com/",
   "logo": {"url": "https://northfieldgoods.com/brand/logo-square.png", "@type": "ImageObject"},
   "contactPoint": {"contactType": "customer support", "@type": "ContactPoint",
     "email": "[ask: support address shown on the site]"},
   "sameAs": ["[ask: official Instagram URL]", "[ask: official LinkedIn URL]"]},
  {"@id": "https://northfieldgoods.com/#website", "@type": "WebSite",
   "name": "Northfield Goods", "url": "https://northfieldgoods.com/",
   "publisher": {"@id": "https://northfieldgoods.com/#organization"}}
 ],
 "@context": "https://schema.org"}
</script>
```

## Example: a product page that sells
```json
<script type="application/ld+json">
{"@graph": [
  {"@id": "https://northfieldgoods.com/products/ridge-jacket#product", "@type": "Product",
   "name": "Ridge insulated jacket", "sku": "RJ-OLV-M", "gtin13": "[ask: barcode from the supplier]",
   "brand": {"name": "Northfield Goods", "@type": "Brand"},
   "image": ["https://northfieldgoods.com/img/ridge-olive-front.jpg"],
   "offers": {"price": 149.00, "priceCurrency": "EUR", "@type": "Offer",
     "url": "https://northfieldgoods.com/products/ridge-jacket",
     "itemCondition": "https://schema.org/NewCondition",
     "availability": "https://schema.org/InStock",
     "shippingDetails": {
       "shippingRate": {"value": 4.95, "currency": "EUR", "@type": "MonetaryAmount"},
       "shippingDestination": {"addressCountry": "ES", "@type": "DefinedRegion"},
       "deliveryTime": {
         "handlingTime": {"minValue": 1, "maxValue": 2, "unitCode": "DAY", "@type": "QuantitativeValue"},
         "transitTime": {"minValue": 2, "maxValue": 4, "unitCode": "DAY", "@type": "QuantitativeValue"},
         "@type": "ShippingDeliveryTime"},
       "@type": "OfferShippingDetails"},
     "hasMerchantReturnPolicy": {"applicableCountry": "ES",
       "merchantReturnDays": "[ask: return window in days]",
       "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
       "returnMethod": "https://schema.org/ReturnByMail", "@type": "MerchantReturnPolicy"}}},
  {"itemListElement": [
    {"position": 1, "@type": "ListItem", "name": "Jackets", "item": "https://northfieldgoods.com/collections/jackets"},
    {"position": 2, "@type": "ListItem", "name": "Ridge insulated jacket"}],
   "@type": "BreadcrumbList"}
 ],
 "@context": "https://schema.org"}
</script>
```
Sale price: put today's price in `price`. Show the earlier price with a `priceSpecification` set to
`priceType` StrikethroughPrice (the schema.org URL), and only when that earlier price was really charged. Every `[ask: ...]`
must be filled by the owner before use.

## Example: a guide
An `Article` (or `BlogPosting`) with `headline`, `datePublished` and `dateModified` with a time zone,
`author` pointing to a `Person` `@id` that has a name and the author page URL, `publisher` pointing to the
Organization `@id`, `image` as an absolute URL, and `isPartOf` the WebSite `@id`. One author entry per
person: the name only (job title goes in `jobTitle`, never "By ...").

## Common defects to look for
- Price with a currency sign or thousands separator (`"€1.299,00"`); currency not a three-letter code.
- Availability written as words ("In stock") instead of the schema.org URL.
- Dates without a time zone, or a `dateModified` that changes on every page load.
- Relative image URLs, images blocked by robots.txt, a logo that's a wide banner or favicon-sized.
- A rating block with no reviews behind it, or a rating the page doesn't display.
- Several `Product` blocks on one product page, or markup for items not on the page.
- Markup price or stock that contradicts the visible page: `Fix now`.

## Validation checklist (put it in each `markup/<template>.md`)
- [ ] JSON is valid: plain quotes, no comma before a closing bracket
- [ ] Live URL in the Rich Results Test: the expected items found, zero errors
- [ ] Schema Markup Validator: no errors for any type
- [ ] Each value matches what the page shows
- [ ] Each `@id` used for one thing only, and no app adds a second Organization or Product
- [ ] Image URLs absolute and crawlable
- [ ] Values come from template fields, so they update themselves
- [ ] After the owner deploys: URL Inspection in Search Console shows the block in the crawled HTML
- [ ] Shopping and Enhancement reports rechecked one to two weeks later

Using the Rich Results Test passes the page or code to Google. For pages not yet public, tell the owner
first, or check the code only in the Schema Markup Validator.
