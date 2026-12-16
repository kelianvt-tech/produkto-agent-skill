# Writing the buyer questions

The questions are the measurement. Vague or flattering questions give a confident, useless report.

## 1. Draw the map first
Before writing a single question, note in a few lines: the categories the brand sells in (in the words
buyers use, not the brand's marketing words), the kinds of buyer (size, budget, situation, platform,
who they buy for), the jobs they hire the product for, the competitors buyers compare with, the price
band, and the market (country and language). Every question hangs on one point of this map.

## 2. Collect real wording
Take the words from where buyers already talk, never from the brand's own copy:
- **Search Console** (if the owner has it): Performance, longest date range, filter queries that start
  with who / what / which / how / is / are / can / does / should / best. Long queries read most like AI
  questions.
- **Google "People also ask"** and related searches for each category, in a private window.
- **Reviews**: the brand's and competitors' middle ratings ("good, but no X") become "X with Y" questions;
  "switched from" phrases become alternatives questions.
- **Reddit and forums** from the last year: a thread asking "which X do you all use" is already an AI question.
- **The owner's sales and support questions**, if they share them (keep them anonymous).
Note the source next to each question.

## 3. Write each as a full question, in these types
- **Problem**: the situation, no category named. "how do I know if my mum fell when I'm at work"
- **Category**: "what do families use to check on an elderly parent living alone"
- **Best for a buyer**: "best fall detector for a parent who won't wear a pendant". Write 2 or 3 versions
  for different buyers (budget, situation, size); AI often names different brands per buyer.
- **Comparison**: generic ("wearable vs no-wearable fall detection") and, for brand questions only, named.
- **Alternatives**: "cheaper alternative to <market leader> with no monthly fee"
- **Brand** (a few only): "is <brand> legit", "<brand> price", "does <brand> work with X". These are the only
  questions that may contain the brand's name.
- **Shopping** (stores): "best X under <price> for Y", with the currency symbol, never a bare number
  ("under 39" reads as an age). Price limits must fit the brand's own prices for that kind of product.
- **Local** (only if the brand serves a place): note it and point to the owner; local listings are outside
  this skill.

Rules:
- Never put the brand or its product names in a question, except brand questions.
- In store mode, each question must be one a focus product genuinely answers: a jacket and a toy get
  different questions, never one template with the noun swapped.
- Write in the market's language and spelling. The brand's real angle (veteran-owned, made in the USA,
  vegan, no subscription) is fair game when it's a real buying need; it's often where a small brand can win.

## 4. Tag and prioritise
For each question: type, stage (knows the problem / knows the solution / comparing brands), the buyer, and
**commercial value**, scored from 0 (low) up:
- **3**: the buyer is picking right now and the reply is a shortlist of brands (best for, alternatives,
  comparison, shopping with a budget).
- **2**: category questions; brands tend to come up while the reply explains the options.
- **1**: problem questions; the reply is mostly advice and a brand might come up.
- **0**: definitions and trivia. Drop them.
Lower a question one level if the brand honestly can't win it (wrong buyer, missing feature) and say why.

**Demand:** write which signals exist instead of inventing a volume: Search Console impressions for close
queries, shown in "People also ask", threads asking it, how often customers ask it. High / medium / low /
unknown, with the evidence in one line.

**Money questions** = scored 3, and backed by one or more real demand signals. Aim for 5 to 10 of them.

## 5. Merge and cut
Merge questions an assistant would answer identically (only the wording differs, the type, buyer and limit don't); keep
the most natural wording. Keep them apart when a qualifier changes the answer ("for a renter",
"in the UK", "free"). Cut to 15 to 25.

## 6. Map each to a page
For each question: the page on the brand's site that should answer it (or `gap` and the page type it
needs), and the **win path**: own page, other sites' pages (most "best X" questions are won on other
sites' lists and reviews), or both. One page serves a whole group of close questions.

## Format of questions.md
```
## <category or product handle>
1. best fall detector for a parent who won't wear a pendant
   type: best-for · stage: comparing · value: 3 · demand: medium (PAA, 4 threads) · MONEY
   page: /  · win path: other sites + own page
```
