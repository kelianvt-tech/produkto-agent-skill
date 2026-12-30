---
name: produkto-results
description: Measures what Google, ChatGPT, and Claude actually do for a brand, with free tools (DataForSEO or Produkto's connector optional for repeat checks). Sets up and checks GA4 for AI referrals, reads Search Console (including its generative AI report) and Bing Webmaster Tools' AI performance data, accounts for the AI influence analytics can't see, explains what rose or dropped and the likely cause, keeps a dated log of every change, and repeats the same buyer questions to see what moved. Ends in a monthly report. Use when someone asks "how many visitors does ChatGPT send us", "set up AI referrals in GA4", "are AI Overviews hurting our clicks", "why did our traffic drop", "did our changes work", "report on our AEO work", "re-run the check" or "what changed since last month".
---

# Produkto results

The other Produkto skills change things: pages, listings, pitches, profiles. This one tells the owner
what happened afterwards, honestly. It sets up free measurement, reads what Google and Bing report,
repeats the buyer questions in the same way every time, and writes one monthly report that says what moved,
what probably caused it, and what the numbers can't show.

## When to use it, and when not

Use it once to set up tracking, then monthly; after a batch of changes goes live; when traffic drops or
jumps; or when someone wants proof the AI visibility work did anything.

Not for:
- the first check of which buyer questions name the brand: produkto-agent (this skill repeats it)
- AI answers that get the brand's own facts wrong: produkto-brand-facts
- crawler blocks, indexing, canonicals, a site move: produkto-site-health
- rewriting titles or pages that show up but get no clicks: produkto-page-review
- deciding what new pages to write: produkto-content-plan

## What you need

**Required:** the site, and the brand's main outcome (orders, demo requests, sign-ups, bookings, calls)
with a rough value for each.

**Helpful, all free:** GA4 (Viewer to read; Editor to add a channel group), Search Console, Bing
Webmaster Tools, a form or checkout field asking how people found the brand, 30-90
days of server or CDN logs from the host, sales and support notes, and the dates of past changes.

**With no access to anything:** you can still repeat the buyer questions (step 6) with web search and a
paste pack, and start the change log. Write the setup steps for the owner to do, and say plainly that no
traffic figure was measured.

If produkto-agent already ran, `produkto/<domain>/` holds `questions.md`, `answers.jsonl`, `score.md` and
`company.json` (older runs: `store.json`): the first check is your baseline. If it didn't, run a short version of its prompt step
first and say so.

## Ground rules

1. **Analytics shows a floor.** Many AI visits arrive with no referrer (apps, copied links, people who
   search the brand name later). Put that caveat beside every AI traffic number.
2. **AI traffic is usually a small slice.** If AI looks like a big share of all visits, check the setup
   for false matches and bots before anyone celebrates.
3. **Google's AI answers don't get their own click count.** Visits from AI Overviews and AI Mode are
   mixed into Organic Search in GA4 and into Web in Search Console. Never add them to AI referral totals
   or estimate them as if measured.
4. **Outcomes first.** A handful of AI visits that book demos matter more than many that leave at once.
   Report by landing page and outcome.
5. **Patterns, not proof.** "We changed the page and AI-referred orders rose" is a pattern. Saying the
   change caused it needs a controlled test; say "after", never "because of", without one.
6. **Small numbers swing.** Under about 100 AI visits a month, report counts and 3-month totals, not
   percentage changes. Never quote a percentage change on single-digit numbers.
7. **Keep the method fixed.** Same questions, same apps, same settings, same channel rules. Every change
   to the method goes in the change log with its date, or the trend breaks.
8. **Files only.** You draft channel groups, form fields, redirect fixes and settings changes; the owner
   or their developer makes them. You never change tracking code or account settings yourself.
9. No em dashes, plain words, no promised results, no third-party study figures.

## Steps

Make `produkto/<domain>/results/`.

1. **Start the change log first.** Create `changes.md` (format in `references/repeat-checks.md`). Every
   change to the site, a listing, a profile, a pitch that landed, or the tracking itself gets one line:
   the date it went live, what changed, which pages and buyer questions it is meant to help, the result
   you expect and how you'll see it, and when to look (about 2 and 6 weeks later for AI answers; 7, 14 and
   28 full days later for visits and outcomes). Fill it from the owner's memory and from any earlier
   Produkto files. Pick the outcome and save the "before" figures before a change goes live where you can.

2. **Check GA4's AI channels.** Follow `references/ga4-setup.md`: look for Google's built-in AI
   assistant channel, find AI sources still landing in Referral or Unassigned, draft a custom channel
   group as a fallback that also covers older data, test it for false matches, check that redirects keep
   ChatGPT's `utm_source` tag, and build one saved report by landing page and outcome. Write the findings
   and drafted changes to `setup.md`.

3. **Read Google's side.** Follow `references/google-and-bing.md`, part 1. From Search Console: put the
   latest three months beside the same months of the previous year, page by page, and join it with the generative AI
   report (impressions only, no clicks). Spot-check the top queries for the key pages in a private window,
   noting AI Overviews and AI Mode separately. Sort each key page into one of four groups: cited and fine,
   shown but not cited, simple answers losing clicks, or not affected. Check each page you want cited can
   be (indexed, allowed a snippet, the site included in Google's AI features). Write `google-pages.md`.

4. **Read Bing's side.** Part 2 of the same reference: Bing Webmaster Tools' AI performance report
   (citations in Copilot and Bing's AI answers, the pages cited, sample grounding queries). Export it every
   month, since the dashboard keeps little history. Grounding queries are good material for new buyer
   questions (pass them to produkto-content-plan).

5. **Explain what rose and what dropped.** Part 3 of the reference: find the pages and searches that
   moved (rises, drops, page-2 searches close to page 1, searches shown a lot but rarely clicked, new
   searches), cross-check them with GA4 outcomes, and give each a likely cause from the list there
   (content gone stale, the results page changed, an AI Overview now answers it, title not tempting, page
   doesn't match the search, two pages competing, technical problem, tracking change, season, a Google
   update, or normal noise after a recent change). Check the change log and Google's search status page
   for updates before blaming a page. Give each a priority and the Produkto skill that acts on it.

6. **Repeat the buyer questions.** Follow `references/repeat-checks.md`: the exact questions from
   `questions.md`, the same apps and settings as last time, run twice for the important ones, saved to
   `checks/<date>/`. Score it with produkto-agent's `score.py` and compare with the last check, question
   by question. A move only counts when it holds in two checks in a row. Match each move against the change
   log ("named on 2 more questions, both on pages pitched in the change log on <date>"), as a pattern.

7. **Count what analytics can't see.** Draft a "how did you hear about us?" field with AI options for
   the brand's form or checkout (the owner adds it); trend searches for the brand name in Search Console;
   watch direct visits that land on deep pages; ask sales and support to note every time a customer
   mentions ChatGPT or "AI". If logs are available, count visits from AI crawlers that fetch pages for a
   user, by page, verified against the providers' published addresses (reference part 4). These go in the
   report as a range beside the GA4 figure, never added to it.

8. **Write the monthly report.** `report-<YYYY-MM>.md`, using `references/monthly.md`: outcomes,
   then visits, then visibility (Google and Bing impressions and citations, repeat-check results), then
   the signals analytics can't see, the changes made that month, what moved and the likely cause, and the
   fixes in order. Same layout every month. Then update the "review" lines in `changes.md` that fell due:
   moved, didn't move, mixed, or too early to say, with the evidence.

**If the brand sells products online:** use orders and revenue as the outcome, check that product pages
keep the `utm_source` tag through variant and redirect links, add ChatGPT shopping and Google's product
results to the spot checks, and compare AI-referred revenue per visit with organic search. Feed problems
found on the way go to produkto-shopping.

## With DataForSEO (optional, paid)

The owner pays DataForSEO per call, so follow the cost rules in `../produkto-agent/references/dataforseo.md` first (say the cost, wait for a
yes, log every call). Use the helper `../produkto-agent/scripts/dfs.py`.
- **Repeat checks at scale:** the same questions, same apps, same country, 2 to 3 runs each, every month
  (or more often), saved in a dated folder and scored with `score.py`. Keep a fixed per-run budget the owner
  agreed, and write the cost of each run next to its results.
- **Brand vs competitors over time** from the mentions database, next to your own runs (they measure
  different things: say which is which).

## With Produkto's connector (optional, for Produkto customers)

Produkto already asks the brand's buyer questions every day. Connect it (`../produkto-agent/references/produkto-mcp.md`) and read the trend
(`get_visibility_trend`, `get_visibility`, `get_products`) and the Google traffic (`get_google_traffic`)
instead of re-running checks by hand. Read only; never start a scan unless the owner asks.

## What you hand back

All in `produkto/<domain>/results/`:
- `changes.md`: the dated change log with expected and actual results.
- `setup.md`: what is tracked today, gaps, and each drafted change (channel group, form question, redirect
  fix) with a priority, for the owner to apply.
- `google-pages.md`: key pages by group, the evidence per page, eligibility problems, and whether to leave
  Google's AI features on (default: yes).
- `checks/<date>/`: the questions, answers and score of each repeat check, plus `compare.md`.
- `report-<YYYY-MM>.md`: the monthly report, ending with a "Next" section.

**Next** (end of each report): produkto-page-review for pages Google shows but nobody clicks;
produkto-lists for buyer questions where the cited pages still skip the brand; produkto-content-plan for
new searches and sub-questions; produkto-site-health for indexing or crawler problems found; produkto-agent
to rebuild the question set if the brand's offer has changed.

## Stop and ask the owner if

- Outcomes aren't tracked, or a consent setup leaves most visitors uncounted: say the figures show a
  fraction, and fix tracking before reporting trends.
- AI looks like an unusually large share of traffic: check for false matches and bots first.
- A drop lines up with a site move, redesign or ranking loss: hand it to produkto-site-health first.
- The site is set to exclude Google's AI features, or key templates block snippets: ask if that was
  deliberate before calling it a fault.
- Anyone wants the clicks from Google's AI answers guessed and counted in the AI totals, or a "this
  caused that" claim in a report. Decline that part and say why.
- Logs contain IP addresses or other personal data: only report totals.
- A change needs a login, a setting or code you'd have to touch: draft it and let the owner do it.
