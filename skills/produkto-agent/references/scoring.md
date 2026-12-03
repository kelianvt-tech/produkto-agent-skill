# Recording and scoring answers

## How to ask
For each question: run a web search with the question as a shopper would type it, open the top 3-5
results that actually answer it, and write down the answer a shopper would get: the products and brands
recommended, in order. Don't add your own opinion, and don't favour the store.

A mention only counts when a real brand or product is named. Generic advice ("a fleece-lined jacket",
"a front-clip harness") is not a product and is never counted, as the store or as a competitor.

## answers.jsonl (one line per answer)
```json
{"question": "best dog harness for a dog that pulls", "product": "front-range-everyday-dog-harness",
 "engine": "claude-web", "named": [{"brand": "Rabbitgoo", "product": "No-Pull Harness"},
 {"brand": "Ruffwear", "product": "Front Range Harness"}], "store_named": true, "store_position": 2,
 "cited": ["https://www.example.com/best-no-pull-harness"]}
```
- `engine`: `claude-web` for your own searches; `chatgpt`, `perplexity`, `google-ai-mode` for answers the
  owner pastes back.
- `store_named`: the store's brand or one of its products is named. `store_position`: its place in the
  order (1 = first), null when not named.
- `cited`: every page the answer is built on (the search results you used, or the links in a pasted answer).
- Merge spellings of one brand ("Ruffwear Inc" and "Ruffwear" are one brand).

Then run `scripts/score.py`.
