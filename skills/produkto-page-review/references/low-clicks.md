# Job C: shown often, clicked rarely

Goal: spot pages already on page one that win fewer clicks than this site's own pages normally win at that
spot, make sure the result's wording is really to blame, then draft three options per page and a fair test.

No Search Console means no job C. Say so and offer job A on the owner's key page instead.

## The data
Search Console > Performance > Search results, type Web, the last three months (four weeks will do on a
site with lots of traffic), one country if the brand sells in one.

You want rows that pair one search with one page. Page totals mislead, because one page's average position
blends dozens of searches. Free ways to get the pairs:
- Click each promising page in the Pages tab so it becomes a filter, switch to Queries, export. Repeat.
- Or, in Looker Studio (free), connect Search Console and make a table with Page and Query as dimensions.

Google leaves out rare searches for privacy, so the rows never add up to the page totals. Note this.

## 1. Remove brand searches
People searching the brand's own name click its result far more often than anyone else clicks anything,
which would make every other page look weak. Strip them out with Search Console's branded filter where it
exists, or with a "Doesn't match regex" query filter holding the brand name, product names and the usual
misspellings (ask the owner which).

## 2. This site's own click-rate curve
From the non-brand rows only, sort into position bands: 1, 2, 3, 4, 5, 6-7, 8-10, 11-15. Per band, sum the
clicks, sum the impressions, divide one by the other. (Dividing sums is right; averaging each row's rate
is wrong.) Aim for about a thousand impressions per band, joining a band to the next one when it falls
short. Separate phone and desktop curves if both have enough traffic.

This curve is the only yardstick. Published curves from other sites describe other searches and other
result pages. When most bands stay thin even after joining, tell the owner the data is too small for now.

## 3. Pages that underperform
Keep pairs that are non-brand, sit at position 10 or better, have at least a floor of impressions
(around 300 in three months to start; adjust to the site) and click below their band.
- Expected = impressions times the band's rate.
- Shortfall = expected minus actual clicks.
Total the shortfall for each page and sort. Push pages that bring orders, leads or sign-ups (GA4 by
landing page) higher. Work on the first 10 to 20.

## 4. Is it the wording, or something else?
For each page's one to three biggest searches, open the live results in the owner's country, phone first.
Write down what competes for the click: an AI Overview (and whether this page is among its links), paid
ads, product carousels, videos, image strips, a map, the "People also ask" box, forum threads, news. Also
check whether the search wants something else (a rival's login page, a different need), and whether the
date chart shows the position moving, a season, or a Google update.

Two Search Console quirks:
- A page linked inside an AI Overview is reported at the Overview's position, so "position 1" with few
  clicks can be normal there.
- The generative AI report tells you which pages earned AI Overview or AI Mode impressions, per page and
  not per search. Other features aren't recorded at all, so check them live and note the date.

Label each page: **wording problem**, **busy results page**, **wrong intent**, **someone else's brand** or
**odd data**. Only wording problems continue. Wrong intent goes to produkto-content-plan.

## 5. What does Google display?
For each top search, copy the title link Google shows, the snippet under it, the site name, any date or
extra (stars, price). Put them next to the page's own `<title>`, H1, `og:title` and meta description.
- Google writes its title link from several places (the `<title>`, the visible main heading, `og:title`,
  link text pointing at the page) and swaps out titles it finds empty, out of date, inaccurate, generic,
  repetitive of the site name, or out of step with the main heading. Bringing the H1 into line can be part
  of the fix.
- If the snippet comes from the body, find the paragraph it used. A clearer opening can matter as much.
- A stale date in the result calls for a genuine refresh of the page; a new title won't fix it.

## 6. Read the current wording critically
Are the search terms in the first half of the title, and does the useful part survive trimming (Google
trims by width; around 50 to 60 characters is a rough desktop limit)? Does it look like every sister page,
or like every rival on that results page? Does it say what the reader walks away with? Is the description
there, specific, roughly 120 to 155 characters, with the search terms and one hard detail?

## 7. Three options per page
For each: title, description, the angle, the character counts, and one line of reasoning from what you saw
on the results page. Angles worth trying:
- **The answer up front:** the search words plus the result the reader is after.
- **Hard proof:** a real count, scope or method the brand's pages state.
- **For whom, or what rivals miss:** the audience, or the detail the other titles leave out.

Apply to every option: the search words stay in; the brand name goes last and short, or goes entirely when
Google already prints the site name; no shouting capitals, no emoji, no piles of punctuation; numbers,
years, prices, "free" or "tested" only when true now and kept true; same subject as the H1; it promises
exactly what the page delivers. Missing facts become `[ask: ...]`. Recommend one and say why.

**Top-3 pages carry more risk,** because there the title also feeds ranking. Touch one only when its click
rate is far under this site's curve and the reason is obvious (Google swapped it, it's stale, it's cut off,
it's generic). Start with the description alone (Google states that the meta description isn't used for
ranking), keep the search wording, change a single top-3 page per round, and save the old title so it can
go back.

## 8. Testing it fairly
- Change 10 to 20 pages in one batch and leave a comparable batch alone, so seasons and updates hit both.
- Log each change: address, before and after wording, go-live day. Add an annotation in Search Console.
- The owner requests re-indexing in URL Inspection and checks the results until the new title appears.
  That day is day one.
- Compare 28 days from day one with the 28 days that ended the day before the change. Ignore the gap.
  Whole weeks on both sides cancel out weekday swings.
- Adjust for position: in both periods, each row's expected clicks = impressions times the curve's rate at
  that period's position. A page's score = its actual clicks divided by its expected clicks. Compare the
  before and after scores, and the same change in the untouched batch.
- Keep: the score rose more than the untouched batch's and the main search kept its place. Roll back:
  the main search slipped about one position and stayed there, or the score dropped. Unclear because of low
  traffic: run to 56 days. Look at Google's Search Status Dashboard for updates during the window first.
- Leave test pages alone until the window closes. Under a few hundred impressions per period, changes are
  mostly chance.

## Template: `low-clicks.md`
```markdown
# Shown but not clicked: <site> (<dates>, <country>, <device>)

**In short:** <a sentence>
**Biggest issue:** <a sentence>
**Start with:** <a sentence>

## This site's curve (brand searches removed, <dates>)
| Position band | Click rate | Impressions |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| 6-7 | | |
| 8-10 | | |

## Pages to work on
### 1. <address> · Fix next · shortfall about <n> clicks over <period>
- Main searches: "<search>" at <position>, <impressions> shown, <rate> vs curve <rate>
- Competing for the click (<date>): <list> · observed / from a tool / guessed
- What Google prints: "<title link>" (swapped: yes / no, likely why) · snippet from <meta / body>
- Current wording: "<title>" (<n> chars) · "<description>" (<n> chars)
- Diagnosis: <plain words>
- Recommended: "<title>" (<n>) / "<description>" (<n>) · reason: <...>
- Second: "<title>" / "<description>" · reason: <...>
- Third: "<title>" / "<description>" · reason: <...>
- Change alongside: <the H1 or the opening, if it helps>
- Risk: <the top-3 caution, or low>

## Wording isn't the issue
- <address>: <busy results page / wrong intent / someone else's brand / odd data> · instead: <what to do>

## Test
- Changed batch: <addresses> · untouched batch: <addresses>
- Annotation on <date> · day one is when Google shows the new titles
- Check on <date> · measure: actual against expected clicks, compared with the untouched batch
- Keep, roll back or run longer: <rules above>

## Not checked
- <item>: <how to check it>

## Next
- <Produkto skill>: <why>
```
