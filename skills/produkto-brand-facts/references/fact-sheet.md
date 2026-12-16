# Fact sheet, claim log, consistency check and correction requests

## The fact sheet

One line per fact: `<field>: <fact> | true since <date> | confirmed by <name, role> | visible at <URL or "not on the site yet">`.

**Identity**
- Official name, written exactly (capitals, spacing, symbols). Former names with the date they changed
  ("was called X until March 2025"). Legal name and parent company where public.
- Founding year, home base, the people who run it, but only people already named publicly.

**What it is**
- The one-liner, no longer than 25 words, saying what the brand is, the customer, and the difference. Use the same words on
  the site and every profile.
- Category, in the words a buyer would type: one main, at most two more.
- The customers it suits and the ones it doesn't (size, industry, budget, platform, country).

**Offer and price**
- Every plan, product line or package with the price, currency, billing period, whether tax is
  included, trial or free-tier terms, setup fees and limits. Write the whole thing: "$49 a month per
  location, billed yearly, before tax". Never "from $49".
- Products or plans that were stopped, with the date and what replaced them.

**Where and how**
- Countries and languages served, delivery or service areas, any locations with address and hours.
- Platforms and integrations, each spelled the way that partner spells its own name.
- Certifications and compliance claims with who issued them and when, only while current.

**Policies**
- Refunds, cancellation, warranty, data handling, support hours and channels.

**If the brand sells products online:** add the return window and who pays to send items back, where it
ships, what delivery costs and how long it takes, how refunds are paid, and the main product lines with their price range. Price
or availability that differs between the product page and the shopping feed is `Do now` (feeds and
markup: produkto-shopping).

**A fact that changes between countries** is written once for each country.

Where the facts should live on the site: a company or about page carrying the name, the one-liner and the
profiles the brand runs; prices where people shop or compare plans; each policy on its own page,
in plain text, with a "last updated" date that only changes when a fact changes. A fact found only in a
downloadable file, a picture of text, the chat bubble or the checkout counts as not published.

## Where to compare the brand (step 6)

- The brand's site: homepage, footer, about, contact, pricing, help centre, press page, and the
  Organization markup in the page source (name, url, logo, description matching the one-liner, `sameAs`
  pointing only to profiles the brand runs). Write former names in visible text, not only in markup.
- Listings, for brands that meet customers in person: Google Business Profile, Bing Places, Apple
  Business, Yelp or local directories.
- Profiles: LinkedIn company page, Crunchbase, app stores, marketplaces the brand sells on, partner and
  integration directories, social bios, review sites (Trustpilot, G2 and similar; their review side is
  produkto-reviews).
- Reference sites: Wikidata; Wikipedia, where the brand has an article; the knowledge panel Google shows
  for the name, if there is one.

Table in `claims.md`: `| Place | Name | One-liner | Category | Price | Contact | Action |`, each cell
"same" or what it says instead.

## claims.md format

```
## Claim log
- "<quoted claim>" | <apps>, seen in <k> of <n> runs | <right / out of date / wrong / missing / mixed up with: X>
  | source: <URL / "no link: model memory" / "cited but unsupported"> | route: <site / profile /
  ask the publisher / feedback button> | <Do now / Do next / When there's time / Skip>

## Framing
- Category given: <x> | segment: <x> | grouped with: <brands> | tone and hedges: <x> | vs fact sheet: <same / gap>

## Consistency
| Place | Name | One-liner | Category | Price | Contact | Action |
```

## Fix routes in detail

- **Own pages:** change the text in place. Send retired price and plan pages to their current version
  with a permanent (301) redirect, page to page, never everything to the homepage. Replace old PDFs with
  the current one, or remove them; if a file must stay reachable, ask the developer to mark it
  `noindex` (tells search engines not to list it). After a change, request a recrawl in Search Console
  (URL Inspection) and Bing Webmaster Tools (URL submission). Search Console's removal tool only hides a
  page for a few months, so fix the page too.
- **Old domains:** check they redirect page by page and don't still serve old copies.
- **Profiles the brand controls:** edit them directly; claim the unclaimed ones (Crunchbase, review-site
  vendor accounts, Google's "get verified" flow for a knowledge panel).
- **Wikipedia and Wikidata:** draft a talk-page request with independent sources and a line disclosing
  the connection. On Wikidata a plain factual statement can be corrected with a reference and the
  affiliation disclosed.
- **Engine feedback buttons:** draft the correct fact for the owner to paste into the thumbs-down or
  report option. Log the date. Never count it as the fix.

## Correction request (third-party pages)

One per page, drafted only; the owner sends it.
- Greeting with a first name only if the page gives one, else "Hi,".
- First line names their page plainly from its title.
- Quote the exact sentence that is wrong, then the correct fact, and where on the brand's own site it is
  stated ("our pricing page"). No links in the first message: offer to send the page once they reply.
- One ask: would they update it. Never offer payment for a correction. Never criticise anyone.
- At most ~120 words. Sign "[Your name]" / "[Your role], <brand>".
- Contact: the byline, author page, or the site's contact or corrections page; write down where you found
  it. Never guess an address. One follow-up after about a week, then stop.
- Once a page is fixed, Google's outdated-content tool can refresh its stale search result.
