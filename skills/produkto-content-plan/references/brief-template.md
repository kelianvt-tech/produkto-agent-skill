# Brief template (`briefs/<slug>.md`)

A brief is the contract between this skill, produkto-writer and its 40-point check. If the checker
couldn't fail a draft against it, the brief is too vague. Fill every section; write "none" or
"not checked" rather than leaving one out.

## Rules for the brief
- **New page or improve existing: decide first.** If an existing page already serves the intent, the
  brief improves that page.
- **A page that already ranks:** keep its title and description by default. Change them only when the
  evidence justifies the risk, and write the risk down.
- **The answer goes at the top.** Every page type opens with what the reader came for:
  - "best X" or list: a short list of every pick, one line each, with who it suits;
  - comparison ("X vs Y", alternatives): who should pick which, said plainly;
  - how-to: a two or three sentence summary, then the steps before any background;
  - product, service or landing page: what it is, who it's for, the main facts, and the next click.
- **Facts:** every claim about the brand comes from its pages (with the address) or the owner. Missing
  ones are written `[ask: ...]`. No study numbers from other companies. No medical, legal or result
  promises the brand hasn't approved.
- **Other brands:** named only on a comparison page, with facts from their own pages and the date read,
  each with honest strengths and drawbacks. Never a put-down.
- **Headings are specific to this search.** "Overview" or "Benefits" could sit in any article: rewrite.
- **Markup:** only for what's visible. Don't plan FAQ or HowTo markup to win special results; Google no
  longer shows them. A visible FAQ section is fine.

## Template
```markdown
# Brief: <working title>

**Found:** <the opportunity, one sentence>
**Get this right above all:** <the single make-or-break point for this page>
**First move:** <new page, or improve <address>, and how to start>

## Job
- Type: <new guide / improve existing / landing page / comparison / merge / product or service page>
- Address: <existing URL or proposed /slug>
- Language and country: <...>

## Searches
- Main: <...>   Others: <...>
- Buyer questions it answers (from questions.md): <...>
- Sub-questions it must answer (from sub-questions.md): <...>
- Demand: <figure and source, or not checked>

## Reader and intent
- Who is searching: <...>
- What they're trying to get done: <...>
- Buyer stage: <knows the problem / looking at options / comparing / ready to act / customer>
- Intent: <research / weigh options / purchase / visit in person / contact the brand / get help / mixed>
- The first answer must say: <...>
- This page must not turn into: <e.g. a general blog guide when it's a landing page>

## Why this page, why now
- Supports: <money page: product, service, pricing, contact>
- Evidence: <with labels: measured / observed / guessed>

## What ranks today (from page-type.md)
- Main page type: <n>/10   Angle: <...>   Freshness: <...>
- What the top results cover: <...>
- What they miss that the brand can honestly add: <its own facts, data, experience>
- Boxes on the results page: <AI Overview, People also ask, shopping, video, forums>
- Risks: <forum-heavy, mixed intent, claims that need care>

## Title and description
- New page: <title direction, main heading, description direction>
- Existing page: <keep / change, with the data and the risk>

## Top of the page
- Opening block: <format for this page type, from the rules above>
- The 2-4 sentence answer must cover: <...>

## Outline
- H1: <...>
- H2: <heading in the buyer's words> | why it's here | must include: <table, steps, photos, data, examples>
  - H3: <...>
- FAQ questions (real ones, from People also ask, Search Console or customers): <...>

## Facts and limits
- Facts to use, each with its source page: <...>
- Prices and offers, exact wording: <... or [ask: ...]>
- What it works with, sizes, limits: <...>
- Claims that need a source: <...>
- Claims never to make: <...>
- Other brands that may be named: <none / list, comparison pages only>
- Open questions for the owner: [ask: ...]

## Links
- Main page to link to (the next click): <address>
- Internal links in and out: <address> | suggested anchor wording
- Outside links: <named tools or sources, with their own pages>

## Images and media
- <what> | where it comes from (the brand's own photos first) | alt text | AI-made images allowed: yes / no

## Structured data
- <types, and the visible content each must match>

## Acceptance checks for produkto-writer
- Pass bar: <e.g. the 40-point check passes, and every item below holds>
- Facts that must be exactly right: <...>
- Structure: <answer at the top, outline followed, headings specific>
- Voice: <plain words, no filler, no em dashes, the brand's own tone>
- Links, images, markup: <...>
- Hand-off format: <paste-ready file; the owner publishes>

## What I couldn't check
- <e.g. results read once, from one country; price not confirmed>

## Next
- produkto-writer, with this brief and the facts above.
```

**If the brand sells products online:** for a product or category page brief, list the products by
name and address from `company.json` or `store.json`, the variant facts that differ (sizes, colours), stock and delivery
wording as the store states it, and send product data or feed gaps to produkto-shopping rather than
writing them into the copy.
