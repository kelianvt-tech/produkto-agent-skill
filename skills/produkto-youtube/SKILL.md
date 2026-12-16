---
name: produkto-youtube
description: Finds the buyer questions where AI answers cite YouTube videos and whose videos they pick, drafts pitches to independent creators who review things in the brand's category, and writes titles, descriptions, chapters, captions and site embeds for the brand's own videos so assistants can read and quote them. Use when someone asks "does ChatGPT or Google cite YouTube for us", "which creators should review our product", "should we make videos for AI search", or "fix our video titles and chapters".
---

# Produkto YouTube

Perplexity and Google's AI answers often point to YouTube videos, especially for how-to, setup,
comparison and review questions. This skill finds the questions where that happens for the brand,
starts with the creators whose reviews AI already reads, and then makes sure the brand's own videos
say their answer in words an assistant can read: the title, the description, the chapters and the
captions.

It writes drafts. The owner sends the pitches, uploads and edits the videos, and changes the site.

## When to use it, and when not

Use it when:
- AI answers to the brand's questions cite youtube.com, and the brand's videos aren't among them.
- The brand's product or service is easier to show than to describe: setup, walkthroughs, side by side
  tests, physical products, fixing a problem.
- The brand has videos nobody finds: vague titles, no chapters, unchecked auto captions, not on any page.
- The brand wants honest creator reviews.

Not for:
- Reddit, Quora, LinkedIn and posts for the brand's own social accounts: run **produkto-community**.
- "Best X" articles and comparison pages: run **produkto-lists**.
- Writing and checking the page's markup in depth: run **produkto-shopping** (its markup part works for
  any brand's pages).
- The full set of buyer questions and the first check of what AI says: run **produkto-agent** first.

## What you need

Required:
- The brand's website address, and its main country and language.
- The buyer questions and the pages AI cited. Reuse `produkto/<domain>/questions.md` and
  `answers.jsonl` from the entry skill. If they don't exist, write 10-20 questions yourself, ask them
  with your web search, and say this is a short version.
- The brand's YouTube channel address or a list of its videos, or "no channel yet".

Helpful:
- YouTube Studio access (where views come from, what people searched on YouTube, how long they watch).
- Search Console: its report on which videos Google indexed, and video appearances under Performance.
- Someone who can present or narrate, and real footage of the product or service in use. Without either,
  this skill stops after the creator part (step 3).

With no access to anything: open every cited YouTube link yourself and read its page, look the same
questions up on YouTube and on Google's Videos tab, and give the owner a paste pack so they can ask Perplexity,
Google AI Mode and ChatGPT in a private window and paste the answers back.

## Ground rules

1. **Never send, upload, publish or edit anything.** Everything is a draft in a file.
2. **Never invent facts about the brand,** a video's details, a view count or a creator's email. A
   missing fact is `[ask: ...]`.
3. **Never promise results.** Say what each step does and why.
4. **Video only where it helps.** Definitions, prices and simple lists belong in text on a page. No
   YouTube citations for a group of questions means no video project for it.
5. **Creators before the brand's own channel.** When people ask which option is best or whether
   something is worth buying, assistants lean on independent opinions. Their reviews are the off-site work; the brand's channel comes after.
6. **Real people, real footage, one video at a time.** YouTube excludes mass-produced and repetitive
   videos from earning and requires disclosure of realistic synthetic content. Never plan templated or
   fully AI-made videos, reuploads of other people's work, or bought views, likes, comments or
   subscribers.
7. **No third-party study numbers.** Decide from this brand's own answers.
8. **Plain words, no em dashes, no emoji.**

## Steps

### 1. Which videos AI cites, and who made them
From `answers.jsonl` and any pasted answers, take every cited `youtube.com`, `m.youtube.com` or
`youtu.be` link. Turn each into its video ID (`youtu.be/ID` and `/shorts/ID` are the same video), drop
tracking parts, but save any `t=` value separately: it marks the exact second the assistant sent people
to, and a chapter should start there.

For each question and assistant: how often a YouTube video was cited, and for each video its channel,
who owns it (the brand, a competitor, an independent creator, a media site), how long it runs, when it
went up, its title, whether chapter times appear in the description, whether captions are manual or auto generated, and
whether the description states the answer. Then look at Google's Videos tab for the same questions.
Details are in `references/packaging.md` (audit table).

### 2. Which questions are worth a video
For each group of questions with YouTube citations, ask four things:
- Is YouTube cited by an assistant this audience uses?
- Is video really the better way to answer?
- Does the brand have genuine footage and someone who knows the subject?
- Are the cited videos weak (an outdated version or price, unchecked captions, no chapters, never
  stating the answer)?

All four yes: **Do next**. A brand video already cited with a wrong price or old screen: **Do now**.
If videos are cited but a written page would serve better: **Worth doing** at most. If no video is
cited for the group: **Leave it**.

Formats that usually work: "how to <task> with <product>", "<product> setup", "<A> vs <B> side by side",
"<product> after <n> months", "fix <problem>", "best <category> for <need>, tested". Start with three to
eight. A few careful videos do more than a fixed weekly count.

### 3. Creators to pitch
Follow `references/creator-pitch.md`:
- Start with the independent creators already cited for the brand's questions (step 1), then channels
  whose audience matches. Skip competitors' and other brands' own channels.
- Read each channel's About tab and a few recent videos: does it review things like the brand's, does it
  say how it handles free products, is it active.
- Find a public contact: the email the channel shows on its About tab ("View email address" may ask the
  owner to sign in), a business email in a video description, or the creator's own site. Write down
  where you found it. Never guess an address.
- Draft one short pitch per creator, written for their channel, following Produkto's pitch rules (in
  that file): no links, no mention of AI or search, the creator keeps full control of the verdict.
- Note the disclosure the creator will need if they accept a free product or payment.

**If the brand sells products online:** offer a free product to review, with no obligation. **If it
sells a service or software:** offer a free account or a walkthrough instead.

### 4. The brand's own videos: plan and package
Only for questions marked Do now or Do next, and only with a real presenter and footage. Follow
`references/packaging.md`:
- Long videos, not Shorts, as the thing to be cited. The answer or verdict in the first half minute, said
  out loud and in words on screen, then the proof. Product names, versions, prices and numbers said
  clearly, because that is what the captions will carry.
- A title in the buyer's own words plus the product, version or year. A description whose first two or
  three lines give the answer. Chapters titled as the sub-questions. Captions corrected by hand.
- For existing videos, write the before and after of the title, description and chapters.

### 5. Put each video on the brand's site
Follow the embed part of `references/packaging.md`:
- Each video goes on the brand page that covers its question, next to the part of the page it backs up,
  with the answer and key steps also written out, so the page answers fully without playing.
- A standard YouTube embed, and `VideoObject` markup that matches what's on the page. Check it with
  Google's Rich Results Test and watch Search Console's Video indexing report.
- For the one to three most important videos, consider a page made around the video.

### 6. Measure
Monthly, the same questions, the same assistants, two or three runs each: how often YouTube is cited per
group, whose videos, and whether any of them are the brand's own or a creator's review of it. Also YouTube
Studio's external traffic and search terms, Search Console's video results, and AI referral visits in
GA4 to the pages with embeds. Only call a video "cited" once it appears in at least two monthly checks.
Update a video when the screens or prices in it go out of date.

## With DataForSEO (optional, paid)

The owner pays DataForSEO per call, so follow the cost rules in `../produkto-agent/references/dataforseo.md` first (say the cost, wait for a
yes, log every call). Use the helper `../produkto-agent/scripts/dfs.py`.
- **Which videos AI cites:** filter the mentions database's most cited pages to youtube.com for each
  category phrase, then confirm with live runs (AI Overviews and Perplexity cite videos most often in
  practice; check, don't assume).
- **Live runs per app** of the questions you picked for video, 2 to 3 runs each, recorded in `answers.jsonl`.

## What you hand back

In `produkto/<domain>/youtube/`:

- `YOUTUBE.md`: what you found in three lines; where YouTube is cited (table by question group and
  assistant); questions to make or fix videos for, in order, with the evidence; questions to leave; the
  measuring plan; what you could not check; and **Next**.
- `creators.md`: one block per creator (channel, why them, where the contact came from, subject, pitch,
  disclosure note, follow-up date).
- `videos.md`: per video, the title, the first lines of the description, the chapters, the caption
  checklist and the matching page; before and after for existing videos.
- `embeds.md`: per page, where the embed goes, the text summary, and the `VideoObject` fields.
- `paste-pack.md`: if you made one.

End `YOUTUBE.md` with **Next**: usually **produkto-lists** for the "best X" pages cited beside the
videos, **produkto-shopping** to check the video markup across the site, and **produkto-results** a
month later to re-ask the same questions.

## Stop and ask the owner if

- Nobody can present or narrate and there is no real footage. Say the brand isn't ready for its own videos,
  and stop after the creator pitches.
- A creator deal would need approval of the verdict, hide a free product or payment, or skip YouTube's
  paid promotion setting.
- The plan calls for templated or fully AI-made videos, reuploads, or bought engagement.
- The videos would give health, money, legal or safety advice. They need expert review first.
- A pitch or video would state a fact, price or result the brand hasn't confirmed.
- You have fewer than 10 questions or one run each: present the list as provisional and say so.
