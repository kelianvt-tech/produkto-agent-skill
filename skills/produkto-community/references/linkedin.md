# LinkedIn articles and posts AI can cite

## Check first
For every linkedin.com page cited in the answers, note what it is (a long article, a feed post, a
person's profile, a company page or a newsletter issue), who wrote it, how long it is, its date, and the
passage the assistant leaned on. Add `site:linkedin.com/pulse
<topic>` searches to see what is already published. If no assistant cites LinkedIn for any of the
brand's questions, say so: the article is "worth doing" at most, and the hours may do more elsewhere.

## The author
A real person, posting from their own profile: name, role, profile address, what they know first-hand,
and time to approve drafts and answer comments. Someone else may help with the writing; the
ideas and facts are the author's, and the author signs off on the final text. The brand's company page reshares with its own sentence. LinkedIn bans false
identities and profiles for anyone but yourself, so never draft for a ghost profile.

## Picking the topic
- One group of related prompts per article.
- The best topic is one AI already answers with LinkedIn pages, on which this author holds facts no one
  else could publish. If the current answers come from a stack of look-alike generic guides, real numbers
  stand out.
- Title it as the question or the answer, specific to an audience and a date ("What a 15-person team paid for
  delivery software in 2026", only if those facts are real).
- If the brand's own page should be the source for a prompt, send that page to **produkto-page-review**
  first and make the article the author's own angle on it.

## Material to gather before writing
- Numbers with units, how they were measured, sample size and date (the brand's own data, prices paid,
  a test it ran).
- Named examples or customer quotes only with written permission, personal data removed.
- The calls the author made along the way, the ones that went wrong, and what they would do differently now.
- A source for every outside claim.
Anything missing becomes `[ask: ...]`. Never fill a gap with an invented number or quote.

## Shape of the article
- As long as the material needs, usually somewhere between 500 and 2,000 words. No filler.
- First paragraph: answer the question straight away, naming what it is about. Follow with a single
  sentence on the author and where their knowledge comes from.
- Headings phrased as the follow-up questions a buyer would ask. Each section's first sentence answers
  on its own.
- Facts written out: prices with currency and period, limits, units, "as of <month year>". If the
  editor has no tables, use a list, or an image with the same data also written in the text.
- "Published <month year>" near the top; "Updated <month year>: <what changed>" after edits.
- Close with a brief recap. Link to the brand's site once or twice at most, saying plainly what each
  linked page is.
- Alt text on images. Fill the editor's title and description fields, if it shows them, with the plain
  question and answer.

## Adapting a page from the brand's site
Pick one:
- **LinkedIn first:** written only for LinkedIn; any page on the site treats the subject differently.
- **Adapted:** rewritten in the author's own first-person voice with a new structure and opening,
  keeping the data.
- **Summary and link:** 300-600 words with the key findings, then a link to the full page.
Never paste the site page word for word.

## The companion post
- Put the useful finding in the opening two lines, above LinkedIn's "see more" cut, so a reader who
  never clicks through still learns something.
- Tag people only if they worked on it. No "comment YES for the PDF", no pods, no automated likes or comments.
- Later, one or two more posts from other angles of the same article.

## Before the author publishes
- The author's profile shows their real name and face, a headline naming their job and the brand, the company page linked as employer,
  public visibility on.
- If money, free products or affiliate commission are involved, the article says so in its own text.
- Open the published article logged out in a private window. If it sits behind a login, assistants
  probably can't read it either.
- Posted from LinkedIn's own editor, its own scheduler, or a tool on LinkedIn's official API. No browser
  add-ons that auto-like, auto-comment, auto-connect or auto-message.
- Links back to the site carry tracking tags so GA4 can count the visits, for example
  `?utm_campaign=<article-slug>&utm_source=linkedin&utm_medium=social`.

## Re-test
About three weeks after it goes up, and every month after that, ask the same prompts the same way. Write
down if the article shows up as a source, for which assistant, which passage it took, and if the answer
names the brand. Also read
referral visits by campaign in GA4. Nothing after about three months: rework the opening and the data,
or drop the topic.

## Draft format in linkedin.md
Citation check table, article plan (title, prompts, material, approach), the full draft marked
"awaiting the author", the companion post, the pre-publish checklist, the re-test dates.
