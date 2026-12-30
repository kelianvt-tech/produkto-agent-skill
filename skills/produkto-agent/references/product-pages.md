# Product page fixes

The rules Produkto uses. A page AI shopping assistants can match to a buyer's question says
plainly, early, what the product is, who it's for and the facts buyers filter on.

## Facts
1. Use only facts the product's own page states (title, description, options, specs). Never add a
   material, size, ingredient, certification, benefit, number or claim that isn't there.
2. When a buyer question needs a fact the page doesn't state, don't answer it: add it to **open
   questions** for the owner. Also list the 3-6 facts buyers of this kind of product usually check that are
   missing (for a harness: sizing and girth range, weight, adjustment points, care; for skincare: skin
   type, key ingredients and amounts, size in ml, how to use). One short question each.
3. Dietary, allergen and safety claims stay in the store's exact words ("made without gluten" is not
   "gluten-free"). Never upgrade them.

## Title
BRAND, then the product's own name word for word, then the product type, then 1-2 facts buyers filter on,
most important first, under 70 characters: "Acme Harbour Cap - 100% Cotton Structured Baseball Cap". Every word
must come from the page. If the title already has this shape, keep it.

## Description (about 60-170 words)
- **Opening paragraph, at most 40 words:** what it is, who it's for, the facts buyers filter on. Never
  open with the price, a slogan or the brand story.
- Then labelled lines, only where the facts fill them: **Good for:**, **Not for:** (a stated limit),
  **Made from:** / **Key ingredients:**, **Free of:**, **How to use:** / **Care:**.
- Feature bullets: the feature and, when the page says it, why it matters, in one line.
- Keep stated limits ("not waterproof"). Buyers ask about them.
- Numbers exactly as stated, with units.
- No price, discount or stock anywhere (the store shows those and they change).
- No superlatives ("best", "ultimate"), no hype, no other brands, no mention of AI.
- Keep the store's voice: after the facts, one short line of the current description's personality.
- Never write about the page itself ("as described above", "the product information says").
- No em dashes.

## Spec table
Label and value both from the page, value copied exactly. Ingredient lists go here in full, with only the
2-4 key ones in the description. No price, brand name or product story in the table.

## Output: fixes/product-<handle>.md
```
# <product title>
Page: <url>
Why this page: <which winnable questions it answers, from this run>

## Title
Now: ...
New: ...

## New description
<readable version>

<details><summary>HTML to paste into Shopify</summary>

<html>
</details>

## Spec table
| Label | Value |

## Questions for you (answer these and the page gets stronger)
- ...

## What changed and why
- <change>: <reason, from the page or the questions>
```
Never rewrite a page for a prompt the company already wins. Use this file only when a shop was detected.
