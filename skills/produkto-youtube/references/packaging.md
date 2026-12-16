# Packaging and embedding videos

## Audit table (step 1)
| Question group | Assistant | Times YouTube cited / runs | Video (channel, owner type, length, upload date) | Moment pointed to (`t=`) | Chapters | Captions (manual / auto) | Answer in description | Ours? |
|---|---|---|---|---|---|---|---|---|

How to read it: owner type is brand, competitor, independent creator or media. Manual or auto captions
show in the video's captions menu ("auto-generated"). Note any video that is old, shows an old version
or price, or never states the answer in words: those are beatable.

## Planning a video
- Each video answers one question; if it's broad, give every smaller part its own chapter. The smaller questions a
  buyer looks up along the way make good chapters (**produkto-content-plan** can list them).
- The answer or verdict within the first half minute, said and shown in words, then the proof.
- Real, current footage. The version and recording date shown or said. Someone on camera whose name and job are given.
- Speak names, prices, versions and figures slowly and clearly.
- Length is whatever the task takes. Cut long intros, recaps and filler.
- Shorts are fine as clips taken from the long video that send people to it.

**If the brand sells products online:** show the product in use for the need in the question (size,
fit, setup, care), with the exact product name and variant said out loud.

## Title
- YouTube allows 100 characters, but searches and phones cut it shorter, so lead with what matters.
- Use the words a buyer would type for the task or question, then name the exact product, version or
  year. For example "<Product> setup with <tool>: full 2026 walkthrough" rather than "<Brand> tips #12".
- Title and thumbnail promise only what the video really shows; YouTube treats misleading ones as
  clickbait.

## Description
1. Opening lines: answer the question in a sentence or two, with the product's name and who it suits.
2. Key facts with dates (prices, versions, sizes), each from the brand's pages or `[ask: ...]`.
3. The chapter list.
4. A link to the matching page on the brand's site.
5. Sources, and any sponsorship disclosure.
No keyword lists. YouTube says the title, thumbnail and description matter more than tags, and too
many tags in a description breaks its spam rules.

## Chapters (YouTube's own rules)
- Write the times into the description. YouTube needs the list to start at `00:00`, run in time order,
  hold three or more entries, and give every chapter at least 10 seconds.
- Title each one as a sub-question: `03:12 How much does it cost?`
- Hand-written times win over the chapters YouTube makes on its own, and Google may show them in
  results as key moments.

## Captions
- In YouTube Studio's Subtitles section, either fix the automatic captions line by line or upload your
  own checked file (SRT or VTT). Check every product name, number, competitor name and technical word by hand: an assistant
  quoting a wrong caption line is quoting the brand.
- Make sure the video's language setting is right. Only add translated captions for markets the brand
  sells in, and only once someone has checked them.
- Keep a cleaned, readable transcript for the site page.

## Before and after (existing videos)
```markdown
### <video title>, <address>
Title now: ...            Title new: ...
Description now (first lines): ...
Description new (first lines): ...
Chapters new: 00:00 ... / 01:10 ... / ...
Captions: auto -> needs checking: <names, numbers to fix>
Matching page: <address>
Why: <the question it answers, the evidence>
```

## Embedding on the site
- One matching page per video, the one answering the same question. Put the player next to
  the part of the page it backs up, and write out the answer and steps (or the cleaned transcript), so the page is
  complete without playing the video.
- Use YouTube's normal embed code (an `<iframe>`), which Google can find. Some speed plugins swap the
  player for a picture until someone clicks; Google may then not index the video on that page. If the
  brand keeps such a plugin for speed, note the trade-off.
- `VideoObject` markup (structured data that tells search engines about the video) that matches what is
  visible:
  - needed: `name`, `thumbnailUrl`, `uploadDate` (ISO 8601 with a time zone, e.g.
    `2026-11-03T10:00:00+01:00`);
  - good to add: `embedUrl`, a `description`, the length as `duration` in ISO 8601 form (8 minutes 30
    seconds is `PT8M30S`), and `contentUrl` only when the brand hosts the video file itself.
  Check it with Google's Rich Results Test.
- Google only gives video features to a page whose main purpose is the video (a "watch page"). When the video
  only backs up an article, Search Console reports that it isn't on a watch page. That is normal for such
  pages, not something to fix.
- For the one to three most important videos, a page built around the video: player first, a title and
  intro of its own, then the written summary and transcript, and a link to the related article.

## The channel
Fill in the About section honestly, use the brand's name and short description exactly as on its other
profiles (see **produkto-brand-facts**), link to the site, and upload at a pace the brand can keep. AI tools may help
with scripts and edits, but YouTube's rules require a label on any video showing realistic made-up
people, voices or events.

## Format in embeds.md
Per page: address, which video, where the embed goes, the summary text, the `VideoObject` fields filled
in (or `[ask: ...]`), watch page or supporting video.
