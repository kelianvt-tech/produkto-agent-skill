# Competitor diagnosis

A label such as "not mentioned" is not a diagnosis. After scoring, run `scripts/pages.py` and
`scripts/diagnose.py`, then verify the candidate page matches.

## What to check
1. **Lost prompts.** Discovery prompts where the company was not recommended, or not mentioned if
   recommendation labels are still missing.
2. **Cited pages.** `scripts/pages.py` saves extracts. Open any page the script could not read.
   Compare cited competitor and third-party pages with the company's closest page.
3. **The concrete gap.** Write one or two sentences: what the cited page states that the company's page
   does not, or that no company page covers this prompt.
4. **Mention gap.** Lists, review sites, Reddit or forum threads, and YouTube videos that name
   competitors and not the company.
5. **Existing pages.** Matching uses the crawled pages and the full sitemap. A match is a candidate.
   Open the page and confirm it answers the prompt. If it does, the fix is an edit, not a new page.

## Bounds
- At most 8 lost prompts in the first pass.
- At most 12 cited pages fetched by the script.
- Page text is read past the opening, not only the first few hundred characters.
- Do not invent a gap for a page that could not be read. Say it was unread.

## Output
`diagnosis.md`, `diagnosis.json` and `pages/`. The report's "why the company lost" section should use
these gaps, not only the score labels.
