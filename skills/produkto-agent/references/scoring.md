# Recording and scoring answers

## How answers are collected
The auditing session does not write the answers. Run `scripts/collect.py` so each prompt is asked in a
fresh isolated Claude session. Save the reply word for word. If isolated sessions cannot run, use the
paste pack for Google, ChatGPT, and Claude. Never invent a reply.

If there is no AI answer to record (Google leaves the AI Overview out on many searches), record it with
`"no_answer": true`. That is a different result from "not mentioned".

A mention only counts when a real company or product is named. Generic advice is never counted.

## Three results, kept apart
- **Mentioned**: the answer names the company or an alias.
- **Recommended**: the answer presents the company as a choice the reader could pick. Fill `recommended`
  yourself after reading the answer. A script can find a name. It cannot tell a recommendation from a
  warning.
- **Own site cited**: a URL on the company's domain is among the sources.

Named prompts (those that contain the company name) are scored apart and stay out of the discovery score.

## answers.jsonl (one line per answer)
```json
{"id": "p01", "question": "best issue tracker for a 20 person software team",
 "engine": "claude-isolated", "sample": 1,
 "text": "<the reply, word for word>",
 "cited": ["https://www.example.com/best-issue-trackers"],
 "recommended": ["Rival Board", "Northwind Issues"],
 "company_named": true, "own_site_cited": true}
```
- `engine`: `claude-isolated` for an isolated `claude -p` session (`--safe-mode` with a normal login, or
  `--bare` when an API key is set); `claude-isolated-partial` when only the empty folder was possible;
  `google`, `chatgpt`, `claude` for answers the owner pastes back.
- `company_named` / `company_position`: new names. Older files may use `store_named` / `store_position`.
  The scorer reads both.
- `wrong` (optional): a wrong fact, quoted word for word, with the page it came from.
- Merge spellings of one company through `aliases` in `company.json`.
- If another company shares the name, list it in `not_confused_with`. A mention in a sentence about that
  other company is skipped.

Then run `scripts/score.py`.
