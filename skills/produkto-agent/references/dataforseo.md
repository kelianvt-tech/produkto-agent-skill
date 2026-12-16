# DataForSEO (optional, paid)

DataForSEO sells API access to search results, AI answers and keyword data. Every skill works without it.
With it, a skill can ask the same questions in ChatGPT, Gemini, Perplexity, Claude and Google's AI results
automatically, many times, and get real search numbers, instead of the owner pasting answers by hand.
The person who runs the skill pays DataForSEO for each call, so the rules below come first.

## Connect
- An account at dataforseo.com, with credit. The API login and password are on its API access page.
- Either set them in the terminal (`export DATAFORSEO_LOGIN=...` and `export DATAFORSEO_PASSWORD=...`)
  and use `scripts/dfs.py` from the produkto-agent skill, or connect DataForSEO's own MCP server if the
  owner already uses it.
- Never write the password into a file, a chat message or a report.

## Rules before any paid call
1. **Say what it costs and wait for a yes.** Work out the number of calls (questions × assistants ×
   runs). Price one call first: run a single task, read the `cost` it reports, multiply, and give the owner
   a range. Default limit $2 a run unless the owner sets another.
2. **Check the balance** first: `python3 dfs.py balance`.
3. **Always send `limit`** where an endpoint has one; rows are billed. Avoid options that cost extra
   unless the job needs them (each endpoint's docs page lists them).
4. **Keep a log:** pass `--log produkto/<domain>/dataforseo-log.csv` so every call and its cost is written down.
5. **Don't buy the same data twice.** Save each answer in the run folder and reuse it: search results for
   about a week, the mentions database for about a month.
6. **Check each task's status** (`20000` means it worked). A failed task is reported, not silently skipped.
7. **Still repeat runs.** One automated answer is still one answer. Ask each money question 2 to 3 times.
8. Prices and fields change: check the endpoint's page on docs.dataforseo.com before the first call of a run.

## Which endpoint for which job (all under `https://api.dataforseo.com`)

**Ask AI the buyer questions** (produkto-agent step 3, produkto-results repeat checks, produkto-brand-facts,
produkto-shopping, produkto-international). Write each answer to `answers.jsonl` with `engine` set.
| Assistant | Endpoint | Main fields |
|---|---|---|
| ChatGPT, as people see it | `/v3/ai_optimization/chat_gpt/llm_scraper/live/advanced` | `keyword` (the question), `location_code` (2840 = US), `language_code`, `force_web_search: true` |
| Gemini, as people see it | `/v3/ai_optimization/gemini/llm_scraper/live/advanced` | `keyword`, `location_code`, `language_code` |
| Perplexity | `/v3/ai_optimization/perplexity/llm_responses/live` | `user_prompt`, `model_name` (list: `.../perplexity/llm_responses/models`), `web_search_country_iso_code` |
| Claude | `/v3/ai_optimization/claude/llm_responses/live` | `user_prompt`, `model_name`, `web_search: true`, `web_search_country_iso_code` |
| Google AI Overviews | `/v3/serp/google/organic/live/advanced` | `keyword`, `location_code`, `language_code`, `load_async_ai_overview: true` (costs a little extra); read the `ai_overview` item and its references |
| Google AI Mode | `/v3/serp/google/ai_mode/live/advanced` | `keyword`, `location_code`, `language_code` |
The "as people see it" endpoints read what the consumer app shows. The "responses" endpoints put the
question to the model directly, and those replies don't always match the app: name the endpoint you used
in the report.

**Which pages and sites AI cites most for a topic** (produkto-lists, produkto-youtube, produkto-community):
`/v3/ai_optimization/llm_mentions/top_mentioned_pages/live` and `.../top_mentioned_domains/live`, with
`target: [{"keyword": "<category phrase>", "search_scope": ["question"]}]`, `platform` (`chat_gpt` or
`google`), `location_code`, `language_code`, `limit`. This is DataForSEO's database of answers it has
collected, not a live answer: use it to find targets, then confirm with live runs.

**Questions where a competitor gets named** (produkto-agent step 2, produkto-content-plan):
`/v3/ai_optimization/llm_mentions/search_mentions/live` with the competitor as the keyword target.

**Brand vs competitors over time** (produkto-results): `/v3/ai_optimization/llm_mentions/multi_target_metrics/live`
with the brand and each competitor as targets. Database counts again: compare with your own live runs.

**Search demand** (produkto-agent step 2, produkto-content-plan, produkto-page-review):
- AI search volume: `/v3/ai_optimization/ai_keyword_data/keywords_search_volume/live` (`keywords`, lowercase).
- Google search volume and difficulty: `/v3/dataforseo_labs/google/keyword_overview/live`.
- Related searches: `/v3/dataforseo_labs/google/keyword_suggestions/live` (it keeps the phrase's meaning;
  broader "ideas" endpoints drift to unrelated topics).
- The top 10 for a search, by country: `/v3/serp/google/organic/live/advanced`.
- What a site already ranks for: `/v3/dataforseo_labs/google/ranked_keywords/live`. Small or new sites
  often have no data here; Search Console stays the source for the brand's own rankings.

**Reviews** (produkto-reviews): `/v3/business_data/trustpilot/reviews/task_post` (`domain`, `depth`,
`sort_by`), then collect with `task_get`; Google reviews through `/v3/business_data/google/reviews/task_post`.

## Example
```
cat > q.json <<'J'
[{"keyword": "best fall detector with no monthly fee", "location_code": 2840, "language_code": "en",
  "force_web_search": true}]
J
python3 dfs.py call /v3/ai_optimization/chat_gpt/llm_scraper/live/advanced q.json \
  --out produkto/<domain>/dfs/chatgpt-q1-run1.json --log produkto/<domain>/dataforseo-log.csv
```
