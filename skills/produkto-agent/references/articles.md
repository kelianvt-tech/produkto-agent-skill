# Page drafts for software companies

Use this file in company mode. Store product and buying-guide drafts stay in `store-articles.md`.
produkto-writer is the full method for a later pass. These drafts are files only. Never publish.

## Facts
- Company facts come from the company's own pages or the owner. A missing fact is `[ask: ...]`.
- Facts about another company come from that company's own site, with the address and the date checked.
- Prices: plan name, amount, billing basis, currency, and the date checked. If the price is not
  published, write "price not published (checked <date>)".
- Sourced statistics are fine when the source, date and what was measured are named. Invented numbers,
  customers, quotes and results are not.
- Say where a competitor is the better fit. A comparison that never concedes a point is not useful.
- Never promise a placement or a link. Never mention AI in a pitch or a public page draft unless the
  page is about that topic.

## Page types
Pick the type from the diagnosis, not from a template.

- **Head-to-head comparison.** One real competitor that wins answers. Same criteria for both. Sourced
  facts and dated prices. A section on who should pick the competitor.
- **Alternatives page.** 5 to 8 real alternatives, including the company only if it honestly belongs.
  Each option gets a real limit.
- **Use-case page.** One buyer or job from a lost prompt, for example "issue tracking for a 20 person
  remote team". Who it is for, the workflow, limits, and the facts that buyer checks.
- **Direct answer page.** Title is the prompt. The first two sentences answer it. Then the detail.
- **Edit to an existing page.** If diagnosis found a page that already covers the prompt, draft the
  missing opening, facts, prices or comparison on that page. Do not write a second page for the same
  prompt.
- **Correction request.** For a third-party page with a wrong fact: the wrong claim, the correct fact,
  the company page that shows it. Under 120 words. Draft only.
- **Profile text.** One consistent short description for review and directory sites, copied from the
  company's own pages.

## Shape for a new page
- Title in the buyer's words.
- Opening that answers the prompt.
- Facts, limits, and prices as text.
- FAQs only if buyers actually ask them.
- About 700 to 1,400 words unless the page is a short profile or correction.
- No em dashes.

## Output
One file per draft:
- `fixes/compare-<slug>.md`
- `fixes/alternatives-<slug>.md`
- `fixes/use-case-<slug>.md`
- `fixes/answer-<slug>.md`
- `fixes/edit-<slug>.md`
- `fixes/correction-<slug>.md`
- `fixes/profile.md`

Each file starts with: the page type, the prompts it targets, the evidence from this run, and whether
an existing page is being improved. Then the draft, then the sources, then the review checklist from
`drafts.md`.
