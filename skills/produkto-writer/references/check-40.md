# The 40-point check

Run it on every draft before the owner treats it as ready. Score against the brief and the facts
sheet, never against your own taste in style. Facts come before polish: a well-written page with one
wrong price fails.

## How it works
1. Read the brief and `facts.md` again. Pull out what the page had to do: the question, the reader,
   the page type, the required sections and links, the facts and the claims to avoid.
2. Check the dealbreakers. Any one of them means FAIL, whatever the score.
3. Score the 8 groups below from 0 to 5. Give the reason for any score under 4.
4. Fix what you can with targeted edits (a fact, the answer block, a missing drawback, a link, the
   markup, a robotic paragraph). Rewrite the whole draft only if the structure is broken throughout.
5. Score again after fixing. Never mark a draft PASS without scoring it again.
6. **PASS** = no dealbreaker, a total of 32 or more out of 40, and no group under 3. The owner may set
   a higher bar.

## Dealbreakers
- The page answers a different question, or is the wrong kind of page for the search.
- No direct answer near the top.
- A brand fact is wrong, or a fact was added that no brand page or owner gave.
- A price, plan, free plan, trial, availability, privacy or "works with" claim is wrong. "Free" when it
  is only a trial counts.
- An invented quote, rating, review count, award, customer name, logo or result.
- A claim about another company with no source or date, or worded as an attack.
- On a comparison: an option with no drawback, the brand's own included, or a commercial tie not
  disclosed.
- Example data not labelled as an example.
- Markup that says something the visible page doesn't.
- On a refresh: the address, title or H1 of a page that gets impressions changed without being flagged
  for the owner's OK.
- Health, money or legal claims with no source.
- Text written for machines only, or instructions to AI assistants in the page.
- Generic AI-sounding prose throughout.

## The 8 groups (5 points each)

### 1. Does the job (0-5)
Right page type and depth for the search and the brief, for the reader named in the brief, without
drifting into general coverage.
5 = fits the search and the reader exactly. 3 = fits but misses one thing readers clearly expect.
1 = the phrase is there but it answers something else. 0 = wrong page type or wrong reader.

### 2. Answers early (0-5)
The answer block is at the top; the summary fits the page type (steps for a how-to, every pick for a
list, the verdict for a comparison, the promise and action for a landing page); key sections open with
their answer; steps sit high on a how-to.

### 3. True to the brand (0-5)
Every brand claim matches `facts.md`. Missing facts are `[ask: ...]`, not guesses. Limits are stated
where a buyer would assume otherwise. Proof is real and its use permitted. Words or claims the brand
doesn't use are absent.

### 4. Fair to others (0-5)
Facts about other companies carry their own page and a date, or are left out. Verdicts are about fit
("best for teams that ..."), not absolute claims. Every option has a real drawback. Each named option
is linked at first mention. Ties are disclosed.
(On pages that name no other company, score whether general claims are sourced and fair.)

### 5. Quotable (0-5)
Each section answers one question in buyer words and opens with a passage that stands alone and names
its subject. Facts have units, dates and conditions. Tables are real tables. Nothing important hides
in an image, a tab or a script. "Who it's for, and who should look elsewhere" is there where it fits.

### 6. Easy to read (0-5)
Plain words, short paragraphs, mixed sentence lengths, about a grade 8 reading level, terms explained.
Specific examples instead of filler. No repeated sentence openings, no copy-paste rhythm in lists, no
hype words, no exclamation marks, no em dashes.

### 7. Findable (0-5)
Main phrase in the title, H1 and first 100 words where natural. Headings in buyer wording. Title and
meta description accurate and short. Links to the brand's action page and related guides, plus where
this page should be linked from. Markup matches the visible text.

### 8. Ready to paste (0-5)
Every field the owner's CMS needs is filled (title, slug, meta, author, date, tags). Photos and
screenshots are either present with alt text or on the "still needed" list. No placeholder links. The
only placeholders left are `[ask: ...]` items, all listed in "Questions for you". The format suits the
CMS and nothing will break the layout.

## check.md
```markdown
# Check: <page>, <date>, round <n>
**Status:** PASS / FAIL
**Score:** <x>/40 (job x, answers early x, brand x, fair x, quotable x, reading x, findable x, paste x)
**Dealbreakers:** none / <list>

## Biggest issues
1. ...
2. ...
3. ...

## Fixed this round
- <section or line>: <what changed>

## Still needed from you
- <facts to answer, photos to supply, permissions to give>

## Worth doing, not required
- <up to 5>

## Could not check
- <e.g. a rival's pricing page blocked our reader; claim removed>
```
