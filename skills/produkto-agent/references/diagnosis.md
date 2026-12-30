# Competitor diagnosis

A label such as "not mentioned" is not a diagnosis. After scoring, run `scripts/diagnose.py`, then
`scripts/pages.py`. Pick company pages yourself. Do not treat an unverified shortlist row as a match.

## What to check
1. **Lost prompts.** Discovery prompts where the company was not recommended, or not mentioned if
   recommendation labels are still missing.
2. **Cited pages.** `scripts/pages.py` saves extracts. Open any page the script could not read.
   Compare cited competitor and third-party pages with the company's closest page.
3. **The concrete gap.** Write one or two sentences: what the cited page states that the company's page
   does not, or that no company page covers this prompt.
4. **Mention gap.** Lists, review sites, Reddit or forum threads, and YouTube videos that name
   competitors and not the company.
5. **Existing pages.** The script shortlists URLs from the crawled pages and the full sitemap.
   Keyword scores are not reliable enough to choose the page. Open the shortlist, and the sitemap
   list in `diagnosis.md` if needed, then pick the page that answers the prompt. If one does, the
   fix is an edit, not a new page. Record the chosen URL in `diagnosis.json` as `own_page` with
   `"verified": true` only after you have opened it.
6. **Absence claims.** Before writing that a company, price or fact is missing from a page, search
   the full saved text in `pages/`, including tables. An excerpt or the opening of a page is not enough.

## Bounds
- At most 8 lost prompts in the first pass.
- At most 12 cited pages fetched by the script.
- Page text is read past the opening, not only the first few hundred characters.
- Do not invent a gap for a page that could not be read. Say it was unread.

## Output
`diagnosis.md`, `diagnosis.json` and `pages/`. The report's "why the company lost" section should use
these gaps, not only the score labels. Unverified shortlist rows must not become "Edit this page" fixes.
