# Quotable sections: checks for every draft, and the rework of a page that exists

An AI assistant rarely uses a whole page. It lifts one section into its answer. So each section has to
make sense read alone, say who it's about, and carry facts that stay true once lifted out. The checks
below apply to every draft. For a page that already exists, do the full rework after them.

## The section checks (every draft)
1. **One question per section.** Each H2 or H3 handles one buyer question, and the heading puts it in
   the buyer's words: "How much does Acme cost for a team of 10?" rather than "Simple, transparent
   pricing". Subheadings belong to the heading above them. The brand name doesn't need to be in every
   heading.
2. **The opening holds up alone.** The first 2-4 sentences (about 40-80 words) answer straight away and
   spell out what they're about: the brand and what it is, or the product, plan or service by name,
   never "it", "we" or "our tool". A yes-or-no question gets yes or no first. A definition reads "X is a
   Y that Z". Add the condition that matters (who, which plan, which country). No "see below", no "as we
   said".
3. **Facts that stay true when quoted.** Write numbers as digits with their unit; prices with currency,
   period and whether tax is included. Date anything that changes ("as of December 2026"). A range says
   what it applies to ("from $29 a month for one user"). Plans, platforms and standards are spelled the
   way their owners spell them.
4. **Real tables.** Plans, specs and comparisons sit in an HTML table with header cells, not in an
   image, a slide or a layout of boxes. If the page has a monthly / yearly price switch, the page text
   must still hold one set of prices with a clear label.
5. **Who it suits, and who should choose something else**, on product, service, pricing and comparison
   pages. Buyers ask for "the best X for Y", and a page that names its Y is easier to match.
6. **Everything agrees.** Prices and claims match the pricing page, the facts sheet and the markup. Fix
   any mismatch first.
7. **Back claims up.** Link the original source where a claim relies on one (a standard, a law, a
   study, the docs). A quote from a named person, with their role and why they'd know, beats a general
   claim. The brand's own data, with how, when and on how many it was measured, is the strongest
   material it has. Make up nothing: a number with no source finds one or comes out.
8. **True before quotable.** Don't stretch a claim to make it snappier. The assistant will repeat the
   stretched version, and the brand answers for it.
9. **One page, one job.** Cover the smaller questions that belong here; give the others their own page
   rather than piling them in. Clear sections help, but don't break the page into one-line scraps.

## The full rework of a page that exists

### 1. What should this page be quoted for?
- The 1-5 buyer questions it should answer (from `questions.md`, the page's Search Console searches,
  People also ask, the owner). Mark the list "guessed" unless you saw real searches.
- For each, the smaller questions an assistant looks up along the way: what it is, how it works, what it
  costs, who it suits, its limits, how it compares, how to set it up. For each smaller question: covered
  here, missing but belongs here, or belongs on another page (name it).
- Where it stands today: from `answers.jsonl`, or ask each question 2-3 times in a private window in
  ChatGPT (search on), Perplexity, Copilot and Google, with the owner pasting back answers and links.
  Note whether this page is cited, which sentence gets used, and which brand gets named.

### 2. List the sections
For each H2 and H3, write down: the heading, its opening 80 words, the buyer question it handles (or
"no question"), the facts inside it, and whether the brand is named. Then decide one move per section:
keep it, rewrite it, split it (it mixes two questions), combine it (one question spread across several
sections), move it to another page, or delete it. Sections that serve no buyer question ("Our story",
"Why choose us") get trimmed or deleted, not polished.

### 3. Rewrite
Put every kept section through the checks above. Example of an opening:
- Before: "We believe every home deserves to shine, and our friendly team is here to make that
  happen. Get in touch below!"
- After: "Brightline Cleaning charges £45 for a standard two-bedroom flat in Leeds, including inside
  windows, and £15 more for an oven clean (prices as of December 2026). Visits are booked online at
  least 48 hours ahead. Brightline doesn't clean offices."

### 4. Clear what hides the answer
- **Not in the page's code.** Open view-source (or switch JavaScript off and reload) and search for each
  key fact. Many AI crawlers don't run scripts, so text that appears only after the scripts load can be
  invisible to them. Google's Rich Results Test shows the page as Google renders it ("View tested
  page"). Site-wide fixes go to produkto-site-health.
- **Folded away in tabs or accordions.** Show the main answer of each section without a click; tuck only
  extra detail away.
- **Only in an image or a PDF.** Write the fact into the page text as well.
- **Boasts with nothing behind them** ("best", "#1", "most trusted"): give them a sourced fact or remove
  them.
- **Tags that stop quoting:** `nosnippet`, a tiny `max-snippet`, or `data-nosnippet` wrapped around the
  very passage that should be used. Flag them to the owner.
- **Behind a login, cookie wall, pop-up or "talk to sales" form.**
- **Walls of text, or sentences with three claims in them.** Break them up.

### 5. The same page for everyone
If you can fetch pages, compare the main text as a normal browser sees it with what Googlebot and
Bingbot get. A CDN, an A/B test or a bot rule can hand crawlers a different or blank page. Some bot
protection checks where a crawler really comes from, so it may refuse a fake Googlebot: a refusal in
your own test proves nothing on its own; check with URL Inspection in Search Console. Never make a
version for bots only. Markup says only what the visible text says.

### 6. Dates
Change the facts first. Only then move the visible "updated" date and the page's modified date, and only
when something real changed (prices, steps, facts, advice). Updating dates just to look fresh is a
warning sign to Google.

### 7. Help and docs pages
- One job per page, its title naming the job and the product ("Sync Acme with Xero"), and the plans or
  versions it works on stated in the opening lines.
- What's needed before starting, then numbered steps in words (screenshots support them, never replace
  them), error messages typed out exactly, and what success looks like.
- Features that were retired say when, and what replaced them. Changelog entries carry dates.
- Public, indexable, linked from the main site, listed in the sitemap.

## Hand back for a rework: `rework.md`
```markdown
# Quotable rework: <address>, <date>
**Found:** <one line, for example "Quoted in 1 of 9 tries; the price only appears in an image; sections open with slogans">
**Matters most:** <one line>
**Do first:** <one line>

## Questions and smaller questions
- <question> (main / supporting): smaller questions <list> (seen / guessed), handled in <section / missing / other page>
- Today: quoted in <k of n> tries on <assistants>; sentence used: "<text>"; brand named in <k of n>

## Section by section
### <old heading> -> <new heading>
- Move: keep / rewrite / split / combine / move / delete. Priority: now / next / nice to have
- Before: "<opening 80 words>"
- After: "<new opening>"
- Facts used: <fact>, source <page or owner>, confirmed yes / [ask: ...]

## What hid the answer, and the fix
## Sources and quotes added
## Dates, crawler vs browser, markup vs text
## Left alone, and why
## Ask again later
- Same questions, same assistants, 2-3 tries each in a private window, once Google and Bing have read
  the page again (URL Inspection shows the last crawl). Then monthly for two months; count a change only
  if both months show it. produkto-results runs this.
```
