---
name: produkto-brand-facts
description: Checks what ChatGPT, Perplexity, Gemini, Copilot and Google's AI answers say about a brand when people ask about it by name (price, what it sells, who it's for, whether it's legit, being mixed up with another company), traces every wrong claim to the page it came from and drafts the fix there. Also writes a confirmed brand fact sheet, the profile to claim in ChatGPT's business listings, and a trust-signal review of the site. Use when someone says "ChatGPT has our price wrong", "AI thinks we're a different company", "what does AI say about us", "is our brand described right", "claim our business on ChatGPT", "Business Hub", "make a fact sheet", "do we look trustworthy" or "check our about page and policies".
---

# Produkto brand facts

When a buyer asks an AI assistant "how much is <brand>?" or "is <brand> legit?", the answer is built from
whatever the web says about the brand, old pages included. This skill finds what the assistants get
wrong, follows each mistake back to where it lives, and drafts the fix at that place. It ends with a fact
sheet the owner has confirmed, a ready ChatGPT business profile, and a list of trust gaps on the site.

This is about AI describing the brand correctly. Being recommended for "best X" questions mostly comes
from the lists, reviews and videos AI reads: that is the work of produkto-lists, produkto-reviews and
produkto-youtube, and it comes first in any plan.

## When to use it, and when not

Use it after a price change, rebrand, new product line or move; when customers or prospects repeat
something wrong "ChatGPT told me"; when a namesake company keeps turning up in answers; before claiming
the brand's profile in ChatGPT; or when the site may look untrustworthy to a stranger.

Not for:
- how often the brand comes up when buyers ask about the category: produkto-agent
- getting onto "best X" pages: produkto-lists; review platforms and review volume: produkto-reviews
- product feeds, prices in AI shopping results and markup: produkto-shopping
- crawler blocks and indexing problems: produkto-site-health
- reworking a page into passages an assistant can lift: produkto-page-review or produkto-writer

## What you need

**Required:** the brand's website and its name exactly as written. Someone who knows the current truth
(owner, founder, finance or product lead). Without them nothing can be marked wrong, only "differs from
the site".

**Helpful:** former names, old domains, common misspellings; a dated list of past price, plan and product
changes; 2-5 competitors and any company with a similar name; logins or owners for the brand's profiles
(LinkedIn, Google Business Profile, Crunchbase, app stores, review sites); support notes quoting what an AI
told a customer; Search Console and Bing Webmaster Tools (free) for brand searches.

**With no access to anything:** public pages only. Read the site with web tools, search for the brand on
Google and Bing, use the Internet Archive (web.archive.org) to date old versions of a page, and give the
owner a paste pack for the AI apps. Say in the report that no fact was confirmed by the owner yet.

## Ground rules

1. **The fact sheet comes first, and only the owner confirms it.** Every fact carries the page where it
   is visible and the date it became true. A fact you can't find is `[ask: ...]`, never a guess.
2. **Never pass your own answer off as an assistant's.** Answers come from the AI apps, run by the owner
   in a private window and pasted back, or from your own web search, labelled `claude-web`. Label every
   answer with where it came from. Nothing paid is required (DataForSEO and Produkto's connector are optional, below).
3. **Report rates, not single answers.** Answers change from run to run. "Old price in 3 of 4 ChatGPT
   runs" is a finding; one odd answer usually isn't. The exception: anything about safety, health,
   legality, money or a named person is raised at once, even if seen only once.
4. **Fix the brand's own site first.** Old pricing pages, PDFs and launch posts on the brand's own domain
   are the most common source and the easiest to change.
5. **Files only.** You draft every change, message and profile text. The owner edits live pages, sends
   correction requests, clicks feedback buttons and claims profiles.
6. **No tricks.** No hidden text for AI, no page versions only bots see, no fake reviews, no editing the
   brand's own Wikipedia article, no fake accounts to bury a complaint. Search engines treat attempts to
   steer AI answers this way as spam.
7. **True criticism is not a wrong fact.** A real pattern of complaints is a product or service problem.
   Note it and suggest a public answer; never try to hide it.
8. No em dashes, no emoji, plain words, no promised results.

## Steps

Make the folder `produkto/<domain>/brand-facts/`. If `produkto/<domain>/` already has files from
produkto-agent, read `store.json` (brand, country, currency), `answers.jsonl` (the brands grouped with
this one and the pages cited) and `site-check.md` before starting. If they don't exist, read the homepage,
about, pricing or product pages, contact and policy pages yourself and say so.

1. **Draft the fact sheet from the brand's own pages.** Follow `references/fact-sheet.md`: identity,
   a one-line description of 25 words or fewer, category, who it is and isn't for, prices and plans
   written in full, where it sells, policies, and what changed when. One line per fact with the page it
   is on and the date. Two pages that disagree with each other are a finding already. Show the draft to
   the owner and mark each line confirmed, corrected or `[ask: ...]`. Write `fact-sheet.md`.
   **If the brand sells products online:** add shipping, delivery, returns and the price range of each
   main product line, and compare a few product pages with the policy pages (they often disagree).

2. **Write the brand questions.** 20-30 questions that name the brand, in the words a buyer uses, from
   `references/brand-questions.md`: what it is, who owns it, price, whether it does something (include 2-3
   things it does not do, to catch a false yes), trust, comparisons, alternatives, and the old name or old
   price. Tag each with the fact sheet lines it tests. These differ from produkto-agent's buyer questions,
   which never name the brand.

3. **Collect the answers.** Write `paste-pack.md`: the questions, which apps to use (ChatGPT in a
   Temporary Chat with search on, Perplexity, Gemini, Google with its AI Overview and AI Mode, Copilot),
   how to keep runs clean (private window, logged out or memory off, the brand's main country), and how
   to paste each answer with its links into `answers/<app>-<date>.md`. Ask price, trust and comparison
   questions three times, the rest twice. Meanwhile run each question once yourself with web search and
   save it as `answers/claude-web-<date>.md`, clearly labelled. For Google, "no AI answer shown" is its
   own result. If the owner can't paste anything back, say the findings rest on web search alone.

4. **Split answers into claims and label each.** One claim per line, quoted, with how many runs and
   apps repeated it. Labels: right; out of date (true once, note when it stopped); wrong (never true,
   including a false yes); missing (the answer skipped a fact or said it couldn't find one that is
   public); mixed up (another company's founder, city, product or reviews attached to this brand; name
   the other company). Note framing separately: the category the answer puts the brand in, the segment,
   which competitors it lumps it with, and hedges like "reportedly". A right fact in the wrong frame is a
   finding. Give each a priority: `Do now` (a wrong or old price, plan, availability or compliance claim,
   an identity mix-up), `Do next` (a key fact missing, the wrong category or segment, a wrong
   integration), `When there's time` (small details), `Skip` (true criticism, opinion, a one-off).

5. **Trace each bad claim to its source.** Open every cited page and find the sentence behind the claim.
   If the page doesn't say it, label it "cited but unsupported" and look for what invited the merge (a
   namesake, an unclear price table). If nothing was cited, treat it as model memory: it changes only
   when the models are retrained, on no public schedule, so search the exact wording on Google and Bing
   (`"<brand>" "<old price>"`, `site:<domain> pricing`, `site:<domain> filetype:pdf`) and list the top
   3-5 pages still repeating it. With Bing Webmaster Tools, check its AI performance report for old
   pricing or plan pages still being cited. For a mix-up, name the other company and what overlaps
   (name, city, category, a similar domain).

6. **Check the brand reads the same everywhere.** Name, one-liner, category, logo, address, phone,
   founding year and prices across the brand's own site and every profile it has. The list of places is
   in `references/fact-sheet.md`. Money facts that differ are `Do now`; description and category are
   `Do next`. Where a much bigger company shares the name, pair the name with the category wherever the
   brand introduces itself ("Acme dog harnesses") rather than fighting for the bare word.

7. **Pick a fix route per claim, from what the brand controls outward.** Own pages: update in place,
   redirect retired price and plan pages to the current one, replace or remove old PDFs, keep a short
   live page for a renamed or discontinued product. Profiles the brand controls: edit, or claim the ones
   it hasn't. Third-party pages: draft one correction request per page (rules in
   `references/fact-sheet.md`). Wikipedia: never edit the article about the brand; draft a talk-page
   request with independent sources and the connection disclosed. The feedback button in each AI app: a
   signal with no promise, logged but never counted as the fix. Write `fixes.md`, most urgent first.

8. **Review trust signals.** Follow `references/trust-signals.md`: who is visibly behind the site, an
   about page with real people, contact details a customer can use, policies in plain text on their own
   pages, named authors where advice is given, first-hand proof on reviews and comparisons, and what
   independent sources say about the brand. Then scan for spam-policy risks, which come before any polish.
   Write `trust.md`.

9. **Prepare the ChatGPT business profile.** Follow `references/chatgpt-profile.md`. The profile may only
   say what the website already says, so list the site fixes first, then write the profile text, the test
   questions for a Business Agent where the brand is eligible, and the claim steps the owner does
   personally. Say plainly that claiming adds a verified profile and insights but does not move the brand
   up in answers. Write `chatgpt-profile.md`.

10. **If the brand has a shop, showroom or office customers visit:** check that name, address, phone and
    opening hours read the same on the website, Google Business Profile, Bing Places and Apple Business,
    and ask "<category> near <city>" and "<brand> opening hours" in the paste pack. Each location is
    claimed separately in ChatGPT. Add a short "Locations" part to `fixes.md`.

11. **Plan the re-check.** Same questions, same apps, same settings, monthly, and 2-4 weeks after a big
    fix. A claim counts as fixed only when it is gone in two checks in a row. Claims from model memory are
    tracked apart because they move slowly. Hand the repeat checks to produkto-results.

## With DataForSEO (optional, paid)

The owner pays DataForSEO per call, so follow the cost rules in `../produkto-agent/references/dataforseo.md` first (say the cost, wait for a
yes, log every call). Use the helper `../produkto-agent/scripts/dfs.py`.
- **The brand questions in every app:** "what is <brand>", "<brand> price", "is <brand> legit",
  "<brand> vs <competitor>", 2 to 3 runs each in ChatGPT, Gemini, Perplexity, Claude, AI Overviews and AI
  Mode, instead of the owner pasting answers. Record each claim and the page it cites in the claim log.
- **Where the brand already comes up:** the mentions database, searched for the brand's name, shows
  questions and pages where AI names it today.

## With Produkto's connector (optional, for Produkto customers)

If the brand uses Produkto, connect it (`../produkto-agent/references/produkto-mcp.md`): read the tracked buyer questions, the daily answers and the
pages they cite (`list_answers`, `get_answer`, `get_citations`), and the Google searches people use to find
the brand (`get_google_research`, `get_google_traffic`). Use them for the claim log and for the questions
the ChatGPT business profile should answer. Through the connector, only read: start nothing paid and
change nothing unless the owner asks for that exact thing.

## What you hand back

All in `produkto/<domain>/brand-facts/`:
- `SUMMARY.md`: three lines (what was found, what matters most, what to do first), the method (questions,
  apps, runs, dates, country, who confirmed the facts), the top fixes, anything escalated to the owner,
  what could not be checked, and a "Next" section.
- `fact-sheet.md`: the confirmed sheet, each fact with its date and page, open `[ask: ...]` lines last.
- `paste-pack.md` and `answers/`: the questions and every pasted or searched answer.
- `claims.md`: the claim log, the framing notes and the consistency table (formats in
  `references/fact-sheet.md`).
- `fixes.md`: fixes in priority order, each with the claims it fixes, the route, the draft (page text,
  redirect, profile edit or correction request) and how the next check will show it worked; a "Skip"
  list with reasons.
- `trust.md`: page profile, trust gaps with fixes, reputation findings with links, spam-policy risks.
- `chatgpt-profile.md`: ready or not and why, site fixes first, profile text, test questions with the
  right answers, claim steps.

**Next** (end of `SUMMARY.md`): produkto-results to repeat the brand questions monthly and watch what AI
sends the brand; produkto-lists if answers lean on lists and comparisons that describe the brand wrongly
or skip it; produkto-reviews if trust questions lean on thin or old reviews; produkto-shopping for
Organization and product markup that matches the fact sheet.

## Stop and ask the owner if

- An answer says anything about safety, health, legal trouble, fraud or "scam", money trouble, a data
  breach or a named person, or could be defamatory. Hand over the quote, app, date, run count and source
  at once, before other work on it. The owner, and their lawyer if needed, decides what to do; you don't
  draft anything to the publisher or the app about it.
- An answer gives the brand an award, guarantee or certificate it never earned. A flattering mistake
  can still land the brand in trouble.
- Nobody can confirm the current facts. Stop at a draft fact sheet.
- The person asking may not own or speak for the brand: only the owner can claim profiles.
- The owner wants a true complaint removed, or asks for hidden text, fake reviews, invented authors or
  edits to the brand's own Wikipedia article. Say no to that part and explain the reason.
- There are fewer than 15 questions or only one run each: label the results as a first look.
