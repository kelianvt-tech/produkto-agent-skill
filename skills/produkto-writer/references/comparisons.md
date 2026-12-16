# Comparison pages: "best X" lists, "X vs Y" head-to-heads, "alternatives to X"

These pages name other companies. That is the point of them, and it is why they have to be fair: a
reader who spots one slanted line stops believing the whole table.

## Before writing
1. **Does the brand belong on this page?** If its offer doesn't honestly answer the search, tell the
   owner and suggest another page. Squeezing it in loses more trust than the page wins.
2. **Ties.** Ask whether the brand sells, partners with or earns a commission from any option. Its own
   product counts. Say so near the top in plain words ("We make <brand>, one of the options below").
   If the owner refuses to say it, stop.
3. **Read the top 5-10 results.** Note their shape (a list, a head-to-head, a table first), how many
   options they cover, and which names keep coming back: those are the options buyers already weigh.
   Note what they do badly: stale prices, no downsides, no clear pick.

## Choosing the options
- **Best X:** collect 8-12 candidates from the names that keep coming back, the leaders on review
  sites for the category, and what the brand's customers say they compared. Keep 5-8, and note why each
  dropped one was dropped (no longer sold, a different category, nothing public to check). Keep the
  biggest name in the category on the list even when it is the brand's toughest rival: leaving it off
  looks like hiding. With under 5 real options, propose a head-to-head or a narrower search instead.
- **X vs Y:** confirm the two are real alternatives for this reader. When they aren't, name the pair
  the reader should compare instead.
- **Alternatives to X:** 5-8 options, each one solving a real reason people move away from X.

## Criteria first, results second
Choose 4-6 criteria that a buyer in this situation actually weighs ("monthly cost with three users",
"days until the first delivery", "dries in under an hour"), and apply the same ones to every option.
For each, say how it was judged: tried on a free plan or trial, read in the docs, the published price,
what customers report. Don't say you tested anything you didn't. If some criteria count more, say why.

## Facts about other companies
- Taken from that company's own pricing page, docs, changelog or product page, with its address and
  the date you read it. Third-party review sites, dated blog posts, AI answers and recall don't count
  for prices or features.
- For prices, write down: the plan that suits this reader and what it costs, the lowest paid plan, and
  whether it is a free plan or a free trial, in the company's own words. Add the billing basis: per
  seat or flat, monthly or annual, currency, tax.
- "Contact sales" becomes "price not published (checked <date>)". When the company's pages contradict
  each other, go with the pricing page and mention the mismatch.
- Unchecked means it stays out, or reads "not stated on their site".

## Downsides and evidence
- Every option, the brand's own included, gets a real downside that would change a buyer's mind.
  "Packed with features" doesn't count. "The cheapest plan can't export to CSV" does.
- At least one genuine photo or screenshot of each option, showing what the criteria judge, not its
  advert image. List any you don't have; never suggest you have them.
- **Alternatives pages:** find why people leave X in its low-star reviews (1-3), community threads,
  and changes to X's own pricing or changelog. Sort them into 3-5 reasons, each with a count of sources
  and one sample link. Summarise in your words; quote briefly with credit; never name private people.
  Tie each alternative to the reason it solves, and say when sticking with X makes more sense.

## Fair wording
Read each line about another company as if their legal team will: is it accurate, up to date, sourced,
and complete enough not to mislead? Never "scam", never security or privacy accusations you can't
prove, never "fastest" or "cheapest" without measurements, never an old fact dressed as current, never
their logo as decoration, never a hint of a partnership that doesn't exist. Then read the brand's own
section as a sceptical buyer: is its downside honest? In regulated markets an expert or lawyer reviews
it first.

Google's spam policies count attempts to steer its AI answers as spam. On the brand's own lists that
means the criteria are set before scoring, the brand isn't placed first by default on every list, and
the disclosure sits in the visible text.

## Page layout
```markdown
title: <search wording first>
meta_description: <who it helps choose, one or two sentences>
url: /<short-name>
updated: <YYYY-MM-DD>

# <H1 in the search's wording>
<One line on who this is for>
<Disclosure, if any>
<The pick: "Choose A when ...; B when ...; C when ...">
## How we compared
<criteria and how each was judged, 3-6 lines>
## At a glance
<table: one row per option, 4-6 columns, prices marked "checked <date>", "not published" where unknown>
## <Option name>
<what it is; who it suits; its real strengths, specifically; its main downside; price and where that
price came from; photo or screenshot; a one-line verdict>
(one section per option)
## <Which to choose, by situation> (head-to-heads) or <Why people move away from X> (alternatives)
## Questions (only ones buyers really ask)
```
- Head-to-heads: compare only where the two differ, and add what switching costs (exporting, importing,
  help moving over).
- Link each option's official site where it's first named. Affiliate links carry `rel="sponsored"`.
  Link the brand's own product and pricing pages.
- Markup: Article, with author and dates. No review or star-rating markup unless the brand collected
  those ratings itself, and never ratings praising its own product.

## Keeping it current
Set the next review about 3 months ahead, sooner in fast-moving categories, plus what pulls it forward:
a price change, a new option, a closure or a takeover. At each review, check every price again, keep
the same address, and move the visible date only when a fact changed.

## Extra parts of facts.md for these pages
- The shortlist, with the reason each dropped option was dropped.
- One row per claim about another company: company, the claim as written, their page, date read, how
  known, confidence (high, medium, low).
- The next review date and what would bring it forward.
