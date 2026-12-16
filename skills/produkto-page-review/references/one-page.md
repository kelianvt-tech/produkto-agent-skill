# Job A: one page against its search

Review one page against one main search. When a page is trying to answer two unrelated needs at once,
report that as the problem and stop; a split page can't be tuned for both.

## Choosing the search
Take the search the owner names. Without one, open Search Console > Performance, add a Page filter for
this address and look at the Queries tab. Pick the search with the most impressions (times the page was
shown) that the page was actually written for, and check it with the owner first. Keep up to five other
wordings people use for the same need.

## Part 1. The gate: can Google index this page?
Check these before reading a word of copy:
- It loads normally (status 200). No chain of hops through redirects, no empty "not found" page served as
  if it were real.
- Nothing tells search engines to skip it: no `noindex` robots tag in the HTML head, no `X-Robots-Tag`
  header saying the same, no robots.txt rule covering it.
- Its canonical (the address Google treats as the main one) is the full address of this very page, written
  the same way (https, host, trailing slash, no tracking tags). Pointing somewhere else on purpose is fine;
  by accident it means this page can't rank, so it's Fix now.
- With Search Console access, URL Inspection should show the page as indexed and the canonical Google picked
  should match the one the page states. A mismatch is Fix now and belongs to produkto-site-health.
- The words are in the HTML the server sends. Compare "view source" with what the browser displays. Text
  that only appears after a click or a script is easy for crawlers to miss.
Any failure here is the whole report. Write it up and stop.

## Part 2. What wins this search today
Spend about five minutes on the top five results in the owner's country:
- Which type of page wins: a guide, a list of options, a product page, a category page, a comparison, a tool.
- Which slant: for beginners, the budget pick, for a specific role, this year's edition.
- Which shape: numbered steps, a table, a calculator, a video.
If almost every winner is another type than the brand's page, that is Fix now and a hand-off to
produkto-content-plan; rewording can't turn a product page into the list people want. If the type matches,
note the two or three things that every winner hands the reader. They anchor Part 4.

## Part 3. What the searcher sees before clicking

**Title tag**
- Is it the only page with this title? Try `site:<domain> "exact title"`. Two or three pages sharing it is
  Fix next; a theme or template stamping the same title on many pages is Fix now.
- The search terms should appear early and naturally, so they survive when the title is shortened. Google
  trims by pixel width rather than a fixed length; roughly 50 to 60 characters fits most desktops. A trimmed
  title that still makes sense can stay.
- It should give a reason to pick this result: what the reader gets, the format, or what is different
  about the brand. Years and counts only when accurate.
- The brand name appears once, briefly, at the end.
- Look the search up and compare the title Google displays with the `<title>`. When Google has replaced it,
  name the probable reason: too long, generic, packed with keywords, or out of line with the H1.

**Meta description** (the short summary under the title)
- One per page, specific to it, using the searcher's words, saying plainly what they'll find. About 120 to
  155 characters usually shows in full; treat it as a guide.
- Google often swaps in text from the page, yet the description still serves as a fallback and is reused
  when the page is shared on social sites.
- None on a page that matters: Fix next. A little over length: Leave it.

**Address**
- Short, lowercase, hyphens between words, containing the main term. If an awkward address already ranks,
  leave it: changing it means a redirect and some weeks of wobble.
- An address with an old year on a page that's meant to last: update the page and keep the address, unless
  the page has almost no traffic to lose.

## Part 4. The page itself

**Main heading and structure**
- Exactly one H1 (main heading) people can see, on the same subject as the title, though the words can
  differ. No H1, a hidden one, or the logo marked up as the H1: Fix next.
- Lay out the H1, H2 and H3 headings in order. Someone skimming only those should understand the answer's
  shape. Headings that name what follows ("What does installation cost?") beat witty ones ("Wrapping up").
- An H2 used only for looks, such as a sign-up box repeated in every sidebar: Worth doing. A heading level
  skipped: Leave it, unless the structure stops making sense.

**The first screen on a phone** (about 390 px wide)
- Questions and explanations: two to four sentences that answer it, straight under the H1.
- How-tos: step one is visible early.
- Lists and comparisons: the top picks or the verdict early.
- Products and services: what it is, who it suits, a price or starting price, and the main button.
- Obstacles to note: a picture that fills the whole screen, a cookie notice stacked on a sign-up pop-up, a
  long story before the point, a contents list ahead of any answer. A pop-up that hides the page as soon as
  someone arrives from Google is Fix next.

**Missing pieces, compared with the winners**
- For each of the five winners, note what it covers (sections, questions answered), what it backs that up
  with (data, examples, real prices), what media it uses, and why a reader would believe it (a named writer,
  hands-on testing, linked sources).
- Count it as a gap only when three or more winners have it, the brand's page doesn't, and a reader would
  miss it. Filler sections and rephrased keywords are not gaps.
- Strong signals: the "People also ask" box, and searches in the page's own Search Console data that no
  part of the page answers.
- When Google shows an AI Overview, write down what that summary already covers and the pages it links to.
  A page that only repeats the summary gives nobody a reason to visit; add what a summary can't: detail,
  worked examples, judgement, real numbers from the brand.
- The best additions are usually things only this brand has: its own data, real photos or screenshots, a
  worked example, a lesson it learned. Use only what the brand states or the owner gives; else `[ask: ...]`.

**Facts that can go out of date**
- Scan for years, prices, version numbers, statistics, screenshots of software, legal references, and
  words like "now", "latest" or "this year". Check each one against today's date and the brand's own pages.
- Compare the "last updated" date shown, the `dateModified` value in the markup, and whether anything real
  changed. Never move a date forward without a real update behind it.
- Out of date on anything touching money, health or the law: Fix now. Otherwise Fix next.

## Part 5. Links

**Pointing to this page**
- Count which of the site's own pages link here, where on them (menu, hub, related-posts box, inside the
  text) and with which clickable words (the anchor).
- No links from inside other pages' text, or only from paginated archives: Fix next. Suggest three to five
  source pages, each with its anchor and the sentence the link goes in. For a full plan, run job D.
- Anchors like "click here" or "read more": Worth doing.

**Pointing away from this page**
- The obvious next stop (the product, pricing, a related guide) is linked from within the text, not only
  from the footer.
- Look for broken links, links that go through a redirect (swap in the final address) and links to pages
  marked noindex.
- Claims should link to where they come from. A paid or affiliate link needs `rel="sponsored"`, a link
  posted by users `rel="ugc"`; paid links without either: Fix next.

## Part 6. Images, video and markup

**Images and media**
- Images in the content are real `<img>` tags, each with alt text (a short description of what it shows),
  width and height set, and the first big image isn't set to load lazily.
- If the winners use media this page lacks (a diagram, a comparison table, screenshots, a video), suggest
  it. Original pictures beat stock ones. Deeper image work belongs to produkto-shopping.

**Markup (structured data, the labels in the code that tell machines what the page is)**
- Find the JSON-LD blocks (`application/ld+json`) in the source and run Google's Rich Results Test. Every
  value must agree with what people see: author, dates, price, rating.
- Expected: Article with author and dates on articles; Product with an Offer on product pages;
  BreadcrumbList where a breadcrumb trail is shown; Organization on the homepage or about page.
- Don't add FAQ or HowTo markup hoping for special result boxes; Google stopped showing those for most
  sites. Markup already there does no harm: Leave it. New markup is drafted in produkto-shopping.

## Part 7. Speed, phone use, and the next step

**Speed and phones**
- Use PageSpeed Insights' real-visitor data and Google's own thresholds: LCP (time until the main content
  shows) up to 2.5 s, INP (how fast a tap gets a response) up to 200 ms, CLS (how much the layout jumps)
  up to 0.1. Say whether the numbers cover this page or the whole site; lab-only scores are weak evidence.
- Text you can read without zooming, buttons big enough to tap, no sideways scrolling, https everywhere.
- Speed breaks ties rather than winning on its own. A failed threshold is usually Fix next.

**The reader's next step**
- Pages that sell: the main button is on the first screen. Pages that explain: a next step comes after the
  answer and once more near the end.
- Fit the ask to the reader. Someone still learning gets something light (a guide, a free tool, a
  template). Someone ready gets buy, trial, demo or quote.
- Beside the button, the things that settle doubt: a clear price, real reviews, a guarantee, delivery and
  returns. Missing on a page that takes money: Fix next.

**If the brand sells products online:** on a product page also check the price shows with its currency,
the stock status, the delivery time and the returns line sit near the button, the variant shown first makes
sense, and the product markup's price and availability agree with the page.

## Writing it up
For every edit give: which element; **Before**, quoted exactly as it reads today (or "missing"); **After**,
ready to paste; one sentence on why, pointing at the evidence; the priority; how you know (observed, from a tool, guessed) and how sure you are; and a risk note when the page sits in the top 3 or the edit touches the title,
H1 or address. Sort by priority, then by likely effect. Keep the main list near 15 and put the rest in a
short "Worth doing" list.

## Template: `review-<page-slug>.md`
```markdown
# Page review: <address>, search "<search>" (<country, language>, <date>)

**In short:** <a sentence>
**Biggest issue:** <a sentence>
**Start with:** <a sentence>

These edits make sure the page states the facts buyers, Google and AI need. The outside pages AI reads
(lists, reviews, videos, threads) usually matter more, so keep those steps first in your plan.

## Snapshot
- Status <code> · indexable yes / no (<why>) · canonical: self / <other address>
- Search Console (<dates>): <clicks> clicks, <impressions> shown, <rate> click rate, position <n>, or "not checked"
- Page type vs the winners: same / partly / different (produkto-content-plan)
- Also on the results page: <AI Overview, People also ask, video, shopping, map>, or "not checked"
- Winners compared: <addresses>

## Edits
### 1. <element> · Fix now
- Before: "<as it reads today, or missing>"
- After: "<ready to paste>"
- Why: <a sentence>
- Evidence: observed / from a tool / guessed · sure / fairly sure / unsure
- Risk: <only when top 3, or when the title, H1 or address changes>

## New sections
- "<heading>": <what goes in it, the brand facts it needs or [ask: ...], an opening line> · <priority>

## Links to add to this page
- On <source address>, the words "<anchor>" in the sentence "<sentence>" · <priority>

## Leave it
- <looks off>: <why it's fine as is>

## Not checked
- <item>: <how to check it>

## Next
- <Produkto skill>: <why>
```
