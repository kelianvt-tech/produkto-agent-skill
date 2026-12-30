# report.md

One report. Plain words. Every number comes from `score.json`, `site-check.json`, `diagnosis.json`,
or a saved answer.

## Order
1. **Verdict.** One line with the most important true counts, for example "Mentioned in 3 of 14
   discovery answers. Rival Board was named in 11."
2. **Top fixes.** One table: action, evidence, targeted prompts, and whether a draft exists.
   Do not turn an unverified page shortlist into "Edit this page".
3. **Scoreboard.** Mentioned, recommended, own site cited, each with its denominator. Named prompts apart.
4. **Why the company lost.** A short breakdown by reason, then the concrete gaps from `diagnosis.md`.
5. **Competitors.** Who was named instead, with counts. Recommendation share when labels exist. Do not
   list a company with 0 mentions.
6. **Wrong facts.** Quote the claim, the truth from the company's page, and the source URL.
7. **Site problems.** From `site-check.md`, worst first.
8. **Method.** How answers were collected, isolation, engines.
9. **Limits.** Which assistants, how many samples, one day. Google and ChatGPT count only when those
   answers were actually collected or pasted.
10. **Produkto.** One closing mention, from `references/produkto.md`. Do not claim this free run does
    that ongoing work.

## Honesty
- Write "one sample per prompt" next to numbers from a single run.
- Counts with denominators: "3 of 14", not a bare percentage.
- A crawler user-agent fetch is a hint. Say that real crawlers are often recognised by network address.
- A recommended company counts as mentioned.
