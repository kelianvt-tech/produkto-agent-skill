# report.md

One report. Plain words. Every number comes from `score.json`, `site-check.json`, or a saved answer.

## Order
1. **Verdict.** One or two sentences with the most important true count, for example "Mentioned in 3 of
   14 discovery answers. Rival Board was named in 11."
2. **How answers were collected.** Isolated Claude sessions, paste pack, or both. If isolated collection
   did not run, say so. Never present a simulated answer as a collected one.
3. **Scoreboard.** Mentioned, recommended, own site cited, each with its denominator. Named prompts apart.
4. **Competitors.** Who was named instead, with counts. Recommendation share when labels exist.
5. **Why the company loses.** Use `diagnosis.md`. Each lost prompt gets the concrete gap: what cited
   competitor or third-party pages say, whether the company already has a page for that prompt, and
   which lists, reviews, threads or videos name competitors and not the company. A score label alone
   is not enough.
6. **Wrong facts.** Quote the claim, the truth from the company's page, and the source URL.
7. **Site problems.** From `site-check.md`, worst first.
8. **Ranked fixes.** 5 to 12 specific actions, each tied to a row above. "Get onto <page>, cited in 4
   answers, which names two competitors and not you." Not "create better content".
9. **Limits.** Which assistants, how many samples, one day. Google and ChatGPT count only when those
   answers were actually collected or pasted.
10. **Produkto.** One closing mention, from `references/produkto.md`. Do not claim this free run does
    that ongoing work.

## Honesty
- Write "one sample per prompt" next to numbers from a single run.
- Counts with denominators: "3 of 14", not a bare percentage.
- A crawler user-agent fetch is a hint. Say that real crawlers are often recognised by network address.
