# Competitor diagnosis

A label such as "not mentioned" is not a diagnosis. After scoring, run `scripts/diagnose.py` and then
read the pages it could not finish by hand if needed.

## What to check
1. **Lost prompts.** Discovery prompts where the company was not recommended, or not mentioned if
   recommendation labels are still missing.
2. **Cited pages.** For each lost prompt, open the competitor and third-party pages the answer cited.
   Compare them with the company's closest page.
3. **The concrete gap.** Write one or two sentences: what the cited page states that the company's page
   does not, or that no company page covers this prompt.
4. **Mention gap.** Lists, review sites, Reddit or forum threads, and YouTube videos that name
   competitors and not the company. Search a few more if the cited set is thin, and say which pages
   you opened.
5. **Existing pages.** If the company already has a page for that prompt, the fix is an edit, not a
   new page.

## Bounds
- At most 8 lost prompts in the first pass.
- At most 12 cited pages fetched by the script.
- Do not invent a gap for a page that could not be read. Say it was unread.

## Output
`diagnosis.md` and `diagnosis.json`. The report's "why the company loses" section should use these
gaps, not only the score labels.
