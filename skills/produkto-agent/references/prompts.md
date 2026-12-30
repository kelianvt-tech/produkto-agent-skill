# Writing the prompts

The prompts are the measurement. Vague or flattering prompts give a confident, useless report.

## 1. Draw the map first
Before writing a single prompt, note in a few lines: the category in the words buyers use, the kinds of
buyer (size, budget, situation, who they buy for), the jobs they hire the product for, the competitors
buyers compare with, the price band, and the market. Every prompt hangs on one point of this map.

## 2. Collect real wording
Take the words from where buyers already talk, never from the company's own copy:
- **Search Console** (if the owner has it): long queries that start with who / what / which / how / best.
- **Google "People also ask"** and related searches for the category.
- **Reviews and forums** from the last year: a thread asking "which X do you all use" is already a prompt.
- **The owner's sales and support questions**, if they share them (keep them anonymous).

## 3. Write discovery prompts and named prompts apart
Discovery prompts never contain the company name. Named prompts do, and they stay out of the discovery
score.

Discovery mix, 12 to 16 prompts:
- **Best / category**: "best issue tracker for a 20 person software team"
- **Buyer words**: the same need without the category's product words, "how do we stop losing bugs in Slack"
- **Persona, size, budget, or country**: "issue tracker under $10 a user for a remote team"
- **Alternatives**: "alternatives to <competitor>"
- **Comparison**: "<competitor A> vs <competitor B>"
- **Price**: "cheapest issue tracker with SSO"
- **Problem**: "how do I give contractors access to tickets without a full seat"

Named prompts, 4:
- "what is <company>"
- "how much does <company> cost"
- "<company> vs <main competitor>"
- "is <company> good for <main use case>"

Rules:
- Never put the company or its product names in a discovery prompt.
- Write like a person types: short, one question, the market's language.
- In store mode, each prompt must be one a focus product genuinely answers.
- Do not write "this app" or "my project". Say the situation instead.

## 4. Tag
For each prompt: type, whether the words are category or buyer, and whether it is a money prompt (the
buyer is picking now). Aim for 5 to 8 money prompts.

## Format of prompts.md
```
## Discovery
1. [p01] best issue tracker for a 20 person software team
   type: best · words: category · MONEY
2. [p02] how do we stop losing bugs in Slack
   type: problem · words: buyer

## Named prompts
1. [b01] what is Northwind Issues
   type: named
```

Also save the same list as `questions.md` so older skills can still read it.

`scripts/collect.py` asks every prompt in this file by default, including the 4 named prompts. Use
`--limit` only for a short smoke test.
