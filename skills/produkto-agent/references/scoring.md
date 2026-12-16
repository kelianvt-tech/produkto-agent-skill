# Recording and scoring answers

## How to ask
For each question: run a web search with the question as a buyer would type it, open the top 3-5
results that actually answer it, and write down the answer the buyer would get: the brands and products
recommended, in order. Don't add your own opinion, and don't favour the brand. Ask each money question
twice (vary the wording a little) and record each run as its own line.

If there is no AI answer to record (Google leaves the AI Overview out on many searches), record it with
`"no_answer": true`. That is a different result from "not named".

A mention only counts when a real brand or product is named. Generic advice ("a fleece-lined jacket",
"a front-clip harness") is not a product and is never counted, as the brand or as a competitor.
In brand mode, `product` holds the category the question is about.

## answers.jsonl (one line per answer)
```json
{"question": "best dog harness for a dog that pulls", "product": "front-range-everyday-dog-harness",
 "engine": "claude-web", "named": [{"brand": "Rabbitgoo", "product": "No-Pull Harness"},
 {"brand": "Ruffwear", "product": "Front Range Harness"}], "store_named": true, "store_position": 2,
 "cited": ["https://www.example.com/best-no-pull-harness"]}
```
- `engine`: `claude-web` for your own searches; `chatgpt`, `perplexity`, `google-ai-mode` for answers the
  owner pastes back.
- `store_named`: the brand or one of its products is named (the field keeps this name in every mode).
  `store_position`: its place in the order (1 = first), null when not named.
- `site_linked` (optional): the brand's own site is among the pages used. Named and linked are different
  results: track both.
- `wrong` (optional): a wrong fact about the brand, quoted word for word, with the page it came from.
- `cited`: every page the answer is built on (the search results you used, or the links in a pasted answer).
- Merge spellings of one brand ("Ruffwear Inc" and "Ruffwear" are one brand).

Then run `scripts/score.py`.
