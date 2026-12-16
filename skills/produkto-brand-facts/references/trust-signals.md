# Trust signals

Look at the site the way a stranger, or a Google quality rater, would. Google trains human raters to judge
experience, expertise, authority and above all trust (often shortened to E-E-A-T). Their ratings help
Google test its systems; Google says this is not a single ranking score. So report what a reader sees,
never a "trust score".

The higher the stakes of the topic (health, money, safety, legal, large purchases), the higher the bar.

## 1. What the page is for
For the homepage and the 3-5 pages that matter most: could a stranger tell in a moment what the page is for? A page
that seems to exist only to rank or to push clicks to someone else is the first gap.

## 2. Who is behind it
- About page: the real people and company, what they do, since when, where they are.
- Contact a customer can use: email, phone where people expect one, a postal address for a business, and
  a legal imprint where the country requires it (for example Germany and Austria).
- One legal name and one owner wherever they appear: terms, footer, about page, outside profiles and
  the Organization markup.
- For sites that publish advice: how topics are chosen, who writes and checks, how AI is used, how
  mistakes are corrected, how the site earns money. A visible correction note on a changed article helps.

## 3. Who wrote it (pages that give advice, reviews or comparisons)
- A byline naming a real person, which links to a page about them: photo, role, the experience that
  matters for the topic in plain words, other work, outside profiles. Missing on a high-stakes or review page: `Do now`; on a general
  blog post: `Do next`. Product, category and tool pages usually don't need one.
- High-stakes pages: a named reviewer with a credential and a date, only if that review happened.
- Warning signs: one generic bio for every author, AI-made headshots, credentials found nowhere else,
  "Admin" or "Team" on advice.

## 4. First-hand proof (reviews, comparisons, how-tos, case studies)
- Own photos, screenshots or video; how things were tested and chosen; real downsides; numbers measured,
  prices paid, time taken; details only someone who used it would notice.
- Warning signs: only the maker's images, specs copied from the maker, no downsides, every product rated
  near the top, "we tested" with no detail.

## 5. Accuracy and dates
- Figures and medical, legal or financial claims link to the original source and match it.
- The page shows when it was first written and last changed, and the markup carries the same dates. Changing a date without changing the
  content is a trust problem.
- Affiliate or sponsored links are disclosed near the top, before the first such link.
- Ads and pop-ups don't cover the main content; on a phone the content starts on the first screen.

## 6. Customer service (brands that sell or take bookings)
- Returns, refunds, shipping, warranty, payment methods and how to complain, reachable from product,
  service and checkout pages.
- The full cost, tax and fees included, is clear before the final step; every page on HTTPS; payment
  through providers people recognise.

**If the brand sells products online:** check that each product page links to shipping and returns, and
that the stated return window is the same on the product page, the policy page and the FAQ.

## 7. Reputation (what others say)
Search `"<brand>" reddit`, `"<brand>" scam`, `"<brand>" reviews -site:<domain>` and `"<brand>" complaints`,
then the main authors' names together with the subject they write on. Look at review platforms, the local consumer bureau, news,
awards, and professional registers for licensed people. Weigh how many, how recent, and whether the same
complaint repeats. Quote what you found with its link; never generalise from one review. Repeated
unanswered complaints, fraud claims, court cases or warnings from a regulator: write down only what the
sources say, with links, and stop (see SKILL.md).

## 8. Markup that describes it
It should mirror visible facts, never replace them. Articles: `author` as a Person with the name and a
link to the author page; published and modified dates. Author pages: a profile page about that Person.
Homepage or about: Organization with name, url, logo, `sameAs` and, where real, legal name, address and
contact point. Writing and testing markup: produkto-shopping.

## 9. Spam-policy risks (these come before everything else)
- Many near-identical pages made mainly to rank (swapped city or product names, publishing bursts, no
  editing).
- Partner content hosted to borrow the site's standing (coupon, loan or casino sections run by others).
- A bought old domain reused for something unrelated (compare its Internet Archive history).
- Fake, paid or positive-only reviews, review gating (asking only happy customers), invented
  testimonials. These break Google's rules and are illegal in the US, UK and EU.
- Invented authors or credentials; pages that are mainly the maker's own description plus affiliate
  links.
Any confirmed one is `Do now`. Ask the owner to check Search Console, Security and Manual actions.

## trust.md format

```
# Trust review: <site>, <date>
What I found / What matters most / What to do first (one line each)

## Pages looked at
- <URL>: purpose <x>, stakes <low / some / high>

## Gaps a stranger would notice
1. <Do now / Do next / When there's time> <the gap, plainly> | what a reader sees: <x> | fix: <change, who does it>
   | evidence: <seen / searched / inferred>

## Reputation
- <link>: <what it says> | weight: <how much this counts>

## Spam rules at risk
- <risk>: <where> | action | manual actions report: <checked: none / found / not checked>

## Skip
## Could not check
```
