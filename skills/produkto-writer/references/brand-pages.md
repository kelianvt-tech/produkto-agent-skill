# Product, service, feature and landing pages

A page about what the brand sells. It should read as a real offer, not a brochure: what it is, a real
look at it, proof, how it works, what it costs, what happens next. Most thin pages are thin because the
good material sits elsewhere on the site.

## 1. Inventory the site first
Read the homepage, pricing, about, help or docs, existing product or service pages, case studies and
related posts. In `facts.md`, list every usable piece with where it lives:
reviews and quotes, how many customers or users, client logos, how the brand started, case studies,
what each plan is called and costs, trials or guarantees, photos, screenshots, demo videos, example
results, FAQs. Note the
brand's existing pages that should link to the new one.

## 2. Read the offer itself
- **Software:** use it the way a new customer would. Note what each screen, button and step is
  called in the product itself, what comes out of it, what a customer must have first (an integration,
  their data, a certain plan), where it stops, and what the first days after sign-up look like. Real screenshots of the screens the page talks about: one near the top, one per main section.
  A drawn mock-up can add to them, never replace them.
- **Physical product:** the product page, the spec sheet, the manual, real photos (in use, close-ups,
  scale). Sizes, materials, care, what's in the box, in the brand's exact words.
- **Service:** show what the client receives: a sample report, a before and after, an anonymised real
  project. Name the steps the brand actually follows.
- Anything you can't see for yourself stays off the page or becomes `[ask: ...]`.

## 3. The checklist
Give every row a status, for the page as it is today or, for a new page, as planned: **Have**, **Thin**, **Missing** or
**Left out** (left out needs a reason), with the source you'll use.

| Part | What it does | Usually found in |
|---|---|---|
| Top of the page | The promise in the buyer's words, using the main search phrase if the page has one; a main button; a smaller no-pressure option; a genuine look at the offer | the offer itself, the search |
| How it works | 3-4 steps, named the way the brand names them | product, docs, the team |
| A closer look | Photos or screenshots with a one-line caption each | product, photo library |
| What you receive | An example of the result, or the thing itself | product, sample data (labelled "Example") |
| What's different | The way it works that sets it apart, including from doing it by hand | product, rivals' own pages |
| Compared with the options | A fair short comparison on the buyer's criteria (rules in `comparisons.md`) | rivals' own pages |
| Proof | Quotes, numbers, a case study, the founder, logos, all real and permitted | homepage, about, review sites, the owner |
| Who it suits, and who it doesn't | Which jobs and situations it fits, and when another choice is better | the owner, sales and support notes |
| After the click | What happens after buying or signing up: setup, delivery, first result | onboarding, policies |
| Price | Plan or price, trial or guarantee terms, what's included, or a link to the one price page | pricing page |
| Questions | Real objections: setup, data, cancelling, returns, limits, "how is this different from X" | support notes, People also ask |
| A short how-to | When the results for the search are guides | an existing guide on the site |
| Closing action | The main action again, saying what happens when they click | the offer |

## 4. Write it
- A single main action. Offer it near the start, again halfway down and once more at the close. Beside
  it, one lighter option at most (a free tool, a sample, a demo video).
- In the order above unless the search results suggest another. Put each photo or screenshot where the
  text talks about it, as `[Photo: <what>, caption: <...>, alt: <...>]`.
- Proof only with a source and the owner's OK. A line like "loved by thousands" needs a real count.
- Samples and example data say "Example". Never present invented numbers as a customer's result.
- Then the honesty pass: is every sentence true today, for the plan or version they'd buy?

## 5. Hand back
`draft.md` with title, meta description, slug, the page, then:
```markdown
## Checklist
| Part | Status | Source | What to do |
## Proof and assets
| What | Where it lives | Used in | Permission: yes / ask / not needed |
## Claims
| Claim as written | Source | Checked on |
## Links: add to this page / link to this page from
## Photos and screenshots still needed
## Questions for you
## What to measure
<the one action to count after launch, and where: GA4 event, form submissions, orders; see produkto-results>
```

---

## If the brand sells products online: product pages in the catalog

This part is about making each product page state the facts a shopper, Google and an AI shopping
assistant check. It is a one-time job per product. Don't present it as what gets the brand recommended;
lists, reviews and videos on other sites do more of that (produkto-lists, produkto-reviews,
produkto-youtube).

### Facts
1. Only facts the product's own page states (title, description, options, specs). Never add a material,
   size, ingredient, certification, benefit or number that isn't there.
2. A fact buyers need that the page doesn't state becomes a question for the owner. Also list the 3-6
   facts buyers of this kind of product usually check that are missing (a harness: girth range, weight,
   adjustment points, care; skincare: skin type, key ingredients and amounts, size in ml, how to use).
3. Dietary, allergen and safety claims stay in the brand's exact words ("made without gluten" is not
   "gluten-free").

### Title
Brand, then the product's own name word for word, then the product type, then 1-2 facts buyers filter
on, under 70 characters: "Acme Harbour Cap, 100% Cotton Structured Baseball Cap". Every word comes
from the page. If the title already has this shape, keep it.

### Description (about 60-170 words)
- Opening paragraph, at most 40 words: what it is, who it's for, the facts buyers filter on. Never open
  with the price, a slogan or the brand story.
- Then labelled lines where the facts fill them: **Good for:**, **Not for:** (a stated limit),
  **Made from:** or **Key ingredients:**, **Free of:**, **How to use:** or **Care:**.
- Bullets: the feature and, where the page says it, why it matters, in one line.
- Keep stated limits ("not waterproof"). Numbers exactly as stated, with units.
- No price, discount or stock (the store shows those and they change). No superlatives, no other
  brands, no mention of AI, no em dashes.
- After the facts, one short line that keeps the current description's personality.

### Spec table
Label and value both from the page, the value copied exactly. Full ingredient lists go here, with only
the 2-4 key ones in the description.

### When not to touch a page
If the product already shows up for the question this page answers, leave it alone. One fix per product;
don't rewrite the same page every few weeks.

### File per product: `product-<handle>.md`
```markdown
# <product title>
Page: <url>
Why this page: <the buyer questions it answers>
## Title
Now: ...
New: ...
## New description
<readable version>
<details><summary>HTML to paste</summary>
<html>
</details>
## Spec table
| Label | Value |
## Questions for you
## What changed and why
- <change>: <reason, from the page or the questions>
```
