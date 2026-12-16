# Job B: a landing page, reviewed for two readers

A landing page (a product, service, pricing or feature page with one main action) is read by two kinds of
visitor. A person, who decides in seconds whether to keep going. And the machines: Google, and the AI
assistants that may quote the page, or describe the brand from some other site if this one is unclear.
Check every section for both.

Keep it to one page, one offer, one action. A page selling two different things to two different groups is
your first finding.

## Scoring
Give each section two marks, one per reader: **Pass**, **Partial**, **Fail** or **Missing**. Use
**Not needed** when the page has no reason to have that section (a single-price product doesn't need a
plan table; a made-to-order service may not list prices but should explain how pricing works). No points
and no percentages: the marks are there to show where the page loses people or machines.

## Before the sections

**1. Can it be found?**
- Status 200, no redirect chain, no `noindex` tag or header, canonical (the address Google treats as the
  main one) pointing at itself unless deliberately elsewhere.
- robots.txt lets in Googlebot and Bingbot. Bing matters too: Copilot and several other assistants build
  on Bing's index.
- robots.txt lets in the crawlers that fetch pages while an assistant writes an answer, if the owner
  wants to show up there: PerplexityBot for Perplexity, OAI-SearchBot for ChatGPT's search, Claude-SearchBot
  for Claude. The training crawlers (GPTBot, ClaudeBot) are a separate choice: blocking them only keeps the
  site out of future model training. Mention it and leave it to the owner.
- A failure here is Fix now and goes at the top. Finish the review anyway, but say nothing else matters
  until it's fixed. If `produkto/<domain>/site-check.md` exists, reuse it.

**2. Is the text there without scripts?**
Fetch the page as plain HTML (`view-source:` or a simple fetch) and look for the headline, the subheading,
the feature names, the prices and the answers to the questions. Google runs scripts; most AI crawlers
don't. Anything that only shows up after a script runs, sits inside an image, or loads when a tab is clicked
is Fail for the machine reader in every section it touches.

**3. The search result itself**
- Title: names what is sold and for whom, uses the main search early in plain words, and keeps the promise
  the headline makes. Brand once, at the end.
- Description: a concrete sentence about the result for the buyer, then the strongest proof or offer.
- Address: readable, with the main term (`/project-accounting`, not `/page-3b`).
- If the owner has a target search, look at what wins it. If lists, guides or comparisons win, no amount
  of section polish will make a landing page rank there: say so and hand to produkto-content-plan.

## The nine sections

| # | Section | For the person | For Google and AI |
|---|---|---|---|
| 1 | Opening line | Someone who has never heard of the brand understands what it is and who it's for from the headline and subheading alone, on a phone. A slogan that only makes sense after the second paragraph fails. | One plain sentence in or just under the H1 (main heading) that defines the offer: "<what it is> for <who>". This is the line assistants repeat when asked "what is <brand>?". It should match the owner's own description. |
| 2 | Call to action | One clear action on the first screen, repeated lower down, with something that lowers the risk beside it ("no card needed", "free returns", "cancel any time"). Two buttons of equal weight: Partial. | The offer is written in text near the button: trial length, free plan, whether a card is needed, demo or self-serve, delivery terms. Assistants get asked "is there a free trial?" and quote this. |
| 3 | Visual | The real thing is shown (photo, screenshot or short video), not an abstract drawing or stock picture. | An `<img>` tag whose alt text (short description) names the product and what is shown, with a caption or nearby sentence saying the same. The main image isn't lazy-loaded and has a width and height. |
| 4 | What it does for the buyer | A few outcomes the buyer cares about, then the features that deliver them. A wall of feature names without outcomes: Partial. | Every feature has a name in real text, best as its own list line or subheading. A feature shown only through an icon, a picture or an animation: Fail, because a crawler can't read them and an assistant asked "can it do X?" will guess. |
| 5 | Social proof | Testimonials from real, named customers who look like the buyer, ideally with a concrete result. Logos alone: Partial. | The proof is text, not part of an image. The page links to the brand's review profiles where they exist, because assistants lean on outside reviews. Don't add review stars markup to testimonials the brand publishes about itself; Google doesn't show those. |
| 6 | Alternatives | The page answers the question every buyer has: why this and not the obvious other option? A short table, a "compared with" section or a "built for" line. | A genuine HTML table or list, fair on both sides, that admits what the offer can't do. Dedicated "<brand> vs <rival>" pages linked from here where they exist; if they don't, produkto-writer can draft them. Never criticise the other brand. |
| 7 | Price | The buyer can see what it costs (at least a "from" price) here or on the next click, and what that buys. Hiding every price behind "get in touch" when it's a product people buy on their own: Fail. | Prices in text with the currency, plan names that match the pricing page, and how billing works (monthly, yearly, per seat, one-off). With no price on the site, assistants quote old or third-party prices. |
| 8 | Objections | The answers cover the real reasons people hesitate (setup, switching, security, sizing, delivery, contracts, support), not filler like "what is <brand>?". | Each question is a heading phrased the way people ask, followed by a short answer that stands on its own and gives specifics. Answers that only load when clicked through a script: Fail. A native `<details>` box is fine. |
| 9 | Who's behind it | A way to reach a person, plus about, privacy, terms and (where relevant) security, shipping and returns pages. | The legal or trading name, a real address or contact route and an about page make it clear a real company stands behind the offer, and they agree with the Organization markup. Its `sameAs` list points to the brand's real profiles. |

**If the brand sells products online:** on product landing pages, section 7 also checks currency,
stock status, delivery time and returns near the button, and that the price in the product markup equals
the visible price for the default variant. Section 5 includes the product's own reviews, shown as text.

## Ask the assistants (spot check)
Write `paste-pack.md` with these four questions, filled in with the brand's name and its main rival (from
`answers.jsonl` if the entry skill ran, else ask the owner):
1. What is <brand>?
2. How much does <brand> cost?
3. Does <brand> offer <the risk remover the page promises: free trial, free returns, a guarantee>?
4. <brand> or <main rival>: which should I choose?

Ask the owner to paste each into ChatGPT (search on), Perplexity and Google, in a private window, and to
paste the full answers back into `answers/chatgpt.md`, `answers/perplexity.md` and `answers/google.md`.
When they do, note per answer what is wrong or missing and which pages it cites. Each mistake traces back
to a section: text that isn't on the page, a fact that differs between pages, or an outside page with old
facts (that last kind goes to produkto-brand-facts). Answers vary between runs and people: report what was
seen and the date, and never call one answer a ranking. If no answers come back, say "not checked".

## Behind the page
- **Speed:** real-visitor data from PageSpeed Insights, phone first, against Google's thresholds (LCP up
  to 2.5 s, INP up to 200 ms, CLS up to 0.1). Say if the data covers the page or the whole site. A slow
  page loses people before it loses rankings: Fix next for both readers.
- **Markup:** Organization (here or on the homepage), plus Product, Service or SoftwareApplication as
  fits, with name, description and offers equal to what's on the page. Values that disagree with the page:
  Fix now. Don't promise rating stars.
- **Phone use:** no sideways scrolling, readable text, buttons easy to tap, no pop-up covering the page
  on arrival.
- **Links in:** the homepage, menu and related articles link here with words that describe the page. Name
  three source pages and the words to use; a full plan is job D.

## The fixes
Order: Fix now (can't be found, or states something false), Fix next (loses sign-ups, sales or clear AI
answers), Worth doing, Leave it. For each: the section, which reader it helps, **Before** quoted as it
reads now (or "missing"), **After** ready to paste, and a sentence on why. Around a dozen in the main list.

## Template: `landing-<page-slug>.md`
```markdown
# Landing page review: <address> (<country, language>, <date>)

**In short:** <a sentence>
**Where people drop off:** <a sentence>
**Where Google and AI get stuck:** <a sentence>
**Start with:** <a sentence>

## Reachable?
- Loads with <code>; indexable: <yes / no>; canonical points to <itself / address>
- Crawler rules in robots.txt:

  | Crawler | Allowed? |
  |---|---|
  | PerplexityBot | |
  | OAI-SearchBot | |
  | Claude-SearchBot | |
  | Googlebot | |
  | Bingbot | |
- Present in the HTML before scripts: the headline (y/n), feature names (y/n), prices (y/n), the answers (y/n)

## Scorecard
| # | Section | Person | Google + AI | The main problem |
|---|---|---|---|---|
| 1 | Opening line | | | |
| 2 | Call to action | | | |
| 3 | Visual | | | |
| 4 | What it does for the buyer | | | |
| 5 | Social proof | | | |
| 6 | Alternatives | | | |
| 7 | Price | | | |
| 8 | Objections | | | |
| 9 | Who's behind it | | | |
| - | Search result (title, description, address) | | | |
| - | Speed, phone, markup, links in | | | |

## Fixes
### 1. <section> · <person / Google + AI / both> · Fix now
- Before: "<as it reads now, or missing>"
- After: "<ready to paste>"
- Why: <a sentence>

## What AI says about the brand (<date>)
- "<question>" on <assistant>: <what it said, what's wrong, pages it cited>

## Leave it
- <looks off>: <why it's fine>

## Not checked
- <item>: <how to check it>

## Next
- <Produkto skill>: <why>
```
