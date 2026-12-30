# Off-site: the pages AI reads instead of yours

AI assistants build their recommendations largely from pages other than the company's own: "best of"
lists, buying guides, reviews, videos. Being on the pages they already cite is often the fastest way in.
This is the short version for a first run; produkto-lists is the full method (scoring, classifying,
corrections, paid-spot checks, the outreach log).

## Which pages
From `answers.jsonl`, on the **winnable** questions, take the cited pages that name competitors and not
the company. Keep: editorial "best X" lists, buying guides, roundups, review articles, YouTube reviews.
Skip: competitors' own sites, marketplaces, forums and Reddit threads (there you
answer as yourself, you don't pitch: produkto-community), review platforms (produkto-reviews), and pages
older than about two years.

Rank: cited in more answers first; small and mid-size sites before big publications (a niche site is far
more likely to add a small company than a national magazine); a page that fits what makes the company
different (its niche, its story, its price) goes up.

## Who to contact
Open the page with your web tool. In this order: the author named on the page (their author page or
site bio), then the site's contact / "write for us" / "submit a product" / press page. Write down where
you found the address. **Never guess an email address.** If none is public, say where to reach them
(contact form, the channel's About tab for YouTube).

## The pitch (one per page)
- Greeting: a first name only when the page gives one; otherwise "Hi,".
- First line: one friendly, plain line about their page, from its title ("I came across your guide to
  issue trackers for small software teams."). Never an invented compliment.
- Next: what makes the company different (who runs it, where it's from, how it's made), only if the company
  says it. Then one sentence on why it fits their page.
- Ask one thing: would they consider it for the page. Offer a free account or trial, if the owner agrees.
- At most 110 words, short paragraphs, no bullets, no exclamation marks, no emoji, no em dashes.
- **No links** (cold emails with links land in spam); share the page once they reply.
- Never promise results, never mention AI or search, never criticise another company. Never promise a
  placement or a link.
- Sign off "[Your name]" and "[Your role], <company>".
- Subject: at most 8 words, the company's angle in it.

## Output: fixes/offsite.md
For each page (up to 8): title and address, how many answers cited it, why it's a good target, who to
contact and where you found them, then the subject and pitch. One follow-up at most, a week later, if no
reply.
