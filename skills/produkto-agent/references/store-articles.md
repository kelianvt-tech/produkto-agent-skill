# Guides for stores

Use this file only when a shop was detected. Company-mode page drafts follow `articles.md`.

A guide that answers a prompt so well an AI assistant would cite it, and recommends the company's own
products where they genuinely fit, in the company's voice. This is the short version for a first run;
produkto-writer is the full method.

## Facts
- Anything about a specific product rests on its own page. List the facts you used under each pick.
- General category knowledge is welcome where it helps the buyer choose, stated as general knowledge.
  No invented statistics, no medical claims, no numbers a product page doesn't state.
- A store buying guide recommends the company's own products. It does not name or criticise another
  company. Comparison pages are a different type.
- Prices only when the prompt names a budget.
- A missing fact becomes an open question for the owner, never a guess.

## Shape
- **Title:** the prompt, or a plain "How to..." line.
- **Dek:** answers the title and names the 1-2 products that best answer it.
- **At a glance:** 3-4 short rows.
- **4-7 sections.** Each heading is a prompt. At least one section helps the buyer choose.
- **0-1 small comparison table** of the company's own options, only stated values.
- **4-6 FAQs.**
- About 900-1,400 words. No em dashes.

## Output: fixes/article-<slug>.md
The article, then the facts behind each pick, then questions for the owner, then which prompts it answers.
