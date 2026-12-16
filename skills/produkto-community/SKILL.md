---
name: produkto-community
description: Finds the Reddit, Quora and forum threads AI already reads for a brand's buyer questions, decides which outside platforms are worth the brand's time, and drafts honest, disclosed replies, LinkedIn articles a real person can publish, and posts for the brand's own accounts made from one page. Use when someone asks "should we be on Reddit", "which threads does ChatGPT cite for us", "where should we post outside our site", "write a LinkedIn article AI will quote", or "turn this page into social posts".
---

# Produkto community

AI assistants often build their answers from what people say on Reddit, Quora, forums and LinkedIn, not
only from brand websites. This skill finds where that is happening for the brand, picks the few places
worth showing up in, and drafts the replies, articles and posts a real person from the brand can use.

It drafts. The owner reads, edits and posts everything by hand, under their own name.

## When to use it, and when not

Use it when:
- AI answers to the brand's buyer questions cite threads, LinkedIn articles or forum posts where the brand
  never comes up, or comes up with the facts wrong.
- Google shows forum threads for the brand's searches.
- The brand wants to "do Reddit" or "do LinkedIn" and needs a way that won't get anyone banned.
- A good page on the brand's site went live and should reach people on the brand's own accounts.

Not for:
- Pitching "best X" lists and comparison pages: run **produkto-lists**.
- Review sites and the brand's ratings there: run **produkto-reviews**.
- Videos, creators and YouTube: run **produkto-youtube**.
- AI repeating wrong facts about the brand: run **produkto-brand-facts**.
- Writing or fixing pages on the brand's own site: run **produkto-writer** or **produkto-page-review**.

## What you need

Required:
- The brand's website address.
- The person who will post: their name, role, what they really know first-hand, and their link to the
  brand. If nobody will post under their own name, the plan shrinks to the brand's own accounts.
- Roughly how many hours a week that person can give.

Helpful:
- The entry skill's files in `produkto/<domain>/`: `questions.md` (buyer questions), `answers.jsonl`
  (cited pages per answer) and `store.json` (what the brand sells). Reuse them; don't redo the work.
- The poster's existing accounts on each platform: username, rough age, activity, any past warnings.
- A Google Search Console export of queries, and GA4 referral visits from reddit.com, quora.com and
  linkedin.com.

With no access to anything: read the brand's public pages with your web tools, write 10-20 buyer
questions yourself (say so in the output), search Google yourself, and give the owner a paste pack so
they can ask ChatGPT, Perplexity and Google AI Mode in a private window and paste the answers back.

## Ground rules

1. **Never post, comment, message or publish.** You write drafts into files. The owner does the rest.
2. **Never invent facts about the brand.** Every claim comes from the brand's own pages or the owner. A
   missing fact is written as `[ask: ...]`.
3. **Never promise results.** Say what a step does and why. No one can say a thread will rank or be cited.
4. **Help first.** A reply must be complete and useful with the brand mention taken out. Name the brand
   only if the person asking would be worse off without hearing about it.
5. **No third-party study numbers.** Decide from this brand's own searches and answers.
6. **Plain words, no em dashes, no emoji** in anything the owner will use.

## The account rules (say these to the owner before any posting plan)

Write this section at the top of `COMMUNITY.md`, in plain words, before any thread, post or schedule:

- **New accounts that post links or send lots of cold messages get banned.** Reddit and most forums
  watch for exactly this. A young account that drops links or messages strangers is the fastest way to
  lose it.
- **One real account per person.** Several accounts for one person, borrowed or bought accounts, or
  hiding your IP address to get around a ban all break the platforms' rules. If an account is banned,
  appeal through the platform's own process; don't make a new one.
- **Say who you are** every time the brand comes up ("I run X" or "I work at X"), in the reply itself.
- **Each community's own rules come first.** They are usually stricter than the platform's.
- **No mass messages, no vote swaps, no planted questions, no AI posting at volume.** Every reply is
  written for its thread and posted by hand.

This skill never plans direct messages to strangers or a second account. If asked to, say no and name
the rule it breaks.

## Steps

### 1. Collect the evidence
Start from the buyer questions. For each one, note:
- Pages from Reddit, Quora, forums, LinkedIn, Medium and similar sites in `answers.jsonl` (`cited`).
- What Google shows in a private window for the brand's main country: forum and discussion results in
  the top 10 and in Google's discussions block.
- `site:reddit.com <topic>`, `site:quora.com <topic>` and `site:linkedin.com/pulse <topic>` searches
  for the main topics. Google often ranks old threads, so note each thread's date.
- Answers the owner pasted back from ChatGPT, Perplexity, Google AI Mode or Copilot, if any.

Write `paste-pack.md` (or reuse the entry skill's) so the owner can check the assistants you can't run.

### 2. Decide which platforms are worth it
Follow `references/platforms.md`. Make one row per platform that showed up: how often it ranks for the
questions, how often AI cited it, which kinds of questions, who already wins there. Give each factor a low, medium or high mark and
write the proof next to it, read the platform's current rules, and give a verdict in
words: **Go**, **Test** (a short trial with a stop date) or **Skip**. Two platforms the poster keeps up with are
worth more than five they abandon. Then strike anything on the no-go list in that file and say which rule it breaks.

### 3. Threads where the brand can honestly help
Only for Reddit, Quora or forums that got Go or Test. Follow `references/threads.md`:
- Shortlist 10-20 threads: ranks or cited, still open for replies (archived or locked threads are for
  measuring only), recently active, and the replies so far are wrong, shallow, out of date or
  skip a good option. If people there are already well served, mark it "Leave it".
- Read each community's rules (sidebar, wiki, pinned posts, any bot replies). Log one line per
  community. When unclear, draft a short note to the moderators for the owner to send.
- Draft one reply per thread, written for that thread: the answer in the first lines, then real detail
  from the poster's experience, fair to other options, disclosure before any brand mention, no link
  unless it is truly the best next resource. Never reuse wording between threads.
- Set the pace: at most one brand-mentioning reply per community per week, and brand mentions in only a
  small share of the poster's activity. A young account answers with no brand mention at all for the
  first weeks.

**If the brand sells products online:** answer the product question the thread asks (size, fit, what
to buy for a need), name the brand's product only where it genuinely fits, and never use a product link
as the reply.

### 4. LinkedIn articles a real person publishes
Only if LinkedIn showed up in step 1 or the audience is B2B. Follow `references/linkedin.md`:
- Pick topics where a cited prompt meets something the author knows that others don't: the brand's own
  numbers, decisions, what failed. One prompt group per article.
- Draft the article built to be quoted: the answer in the opening sentences, headings phrased as the
  follow-up questions, facts with units and dates, a dated "Published" line.
- Adapt, don't paste, any matching page from the brand's site (LinkedIn can't point back to the
  original, so a copy competes with it).
- Draft one companion feed post that makes sense without the click.

### 5. Posts for the brand's own accounts, from one page
Follow `references/social-posts.md`. Only for accounts the brand actually runs:
- Check the page is live, correct and dated. A wrong page goes to **produkto-page-review** first.
- Pull out each idea that works on its own: a figure, a how-to step, a common error, a term
  explained, a question a customer asked. Keep only specific, true, sourced ones.
- Write each idea fresh for each platform it suits, two or three platforms at most. No two posts share a
  sentence or an opening.
- Tag links back to the site so visits can be read in GA4, and spread one page's posts over a few weeks.

### 6. Operating rules and measuring
For each Go or Test platform: who posts, how often (a pace they can keep for three months), who checks
it first, how it is posted (by hand or the platform's own scheduler), and the disclosure wording.
Measure monthly with the same questions and method: threads and articles ranking, whether AI cites them
and reflects the brand's reply, referral visits in GA4, branded searches in Search Console. After about 90 days, drop a
Test platform where nothing has ranked, been cited by AI or brought visitors.

## With DataForSEO (optional, paid)

The owner pays DataForSEO per call, so follow the cost rules in `../produkto-agent/references/dataforseo.md` first (say the cost, wait for a
yes, log every call). Use the helper `../produkto-agent/scripts/dfs.py`.
- **Which threads AI cites:** filter the mentions database's most cited pages to reddit.com, quora.com and
  the forums in the niche, per category phrase; confirm with live runs before writing any reply.
- **Live runs per app** of the buyer questions, to see which threads get cited where.

## What you hand back

In `produkto/<domain>/community/`:

- `COMMUNITY.md`: the account rules (first), what you found in three lines, platform verdicts with
  evidence, the no-go list, operating rules, measurement and stop rules, what you could not check, and
  **Next**.
- `threads.md`: the thread shortlist, the community rules log, and one draft reply per thread marked
  "awaiting the owner".
- `linkedin.md`: the citation check, the article plan, one full draft article and its companion post.
- `posts.md`: angles kept and dropped, one draft per platform, the link tags and a week-by-week schedule.
- `paste-pack.md`: the questions to paste into the AI apps, if you made it.

Leave out any file whose platform got Skip, and say why in `COMMUNITY.md`.

End `COMMUNITY.md` with **Next**: usually **produkto-lists** for the "best X" pages from the same
answers, **produkto-youtube** if video results showed up, and **produkto-results** a month after the
first posts, to re-ask the same questions.

## Stop and ask the owner if

- Nobody will post under their own name. Never create a persona or a "neutral customer" voice.
- They want a second account, an account someone else made or sold, votes from friends or staff, planted questions,
  mass messages, automated posting or AI replies at volume. Decline that part and name the rule.
- An account was banned or restricted. Don't plan around it with a new account.
- A community forbids promotion, or its moderators refused. The brand stays out of it there.
- The poster has no real experience in the topic. Find the right person or skip the thread.
- The topic is health, money, legal or safety, or the thread is a customer complaint (route that to
  support first).
- A reply or article would need a fact, price, customer name or result the brand hasn't confirmed.
