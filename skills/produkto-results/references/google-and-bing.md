# Google, Bing, movement and logs

## Part 1. Google Search Console and its generative AI report

**Pull the data.** Performance > Search results, search type Web, the brand's main country if it serves
one. The report keeps 16 months. For each page per month: clicks, impressions, click rate, average
position. For each key page: its top 20-50 searches in the latest quarter and in the matching quarter one
year earlier (a year apart removes most of the season). The screen export stops at 1,000 rows; for a bigger
site use Looker Studio or the free Search Console API. Strip `#` parts and tracking parameters from
addresses, settle `http`/`https` and the trailing slash, and say how many rows failed to match.

**The generative AI report** (announced by Google in June 2026, on all sites by the end of August 2026):
under Performance, with a Search view (AI Overviews and AI Mode together) and a Discover view. It counts
impressions only, broken down by date, page, device and country; it shows no clicks, searches or position.
- There is little history yet; write down the earliest date that has data.
- "~" or "-" in an export means too small to show, not zero.
- No report at all means either very few AI impressions, or the property is set to exclude Google's AI
  features (Settings). Find out which.
- AI impressions are also inside Web impressions, so a page that starts appearing in AI answers gains
  impressions without clicks and its click rate falls. Read clicks before click rate.
- All links in one AI Overview share its position, so a page "jumping" to position 2 may simply have
  started being cited.

**One row per key page:** AI impressions (3 months), rough AI share (AI impressions divided by Web
impressions, labelled as rough), clicks, impressions, click rate and position this period vs a year
before, and outcomes from GA4 for the same windows. Add a comparison set of 10 or more similar pages with
almost no AI impressions: if they fell just as much, AI answers aren't the main cause.

**Spot checks.** For each key page, its 3-5 biggest searches plus the brand's money searches. Private
window, logged out, the target country, phone and desktop if traffic is split, on two different days
(three for money searches). Record separately for the AI Overview and for AI Mode: shown or not, the
brand cited or not, which of its pages, who else is cited, and whether the brand ranks in the normal top
10. Note "cited, wrong page" and any wrong fact about the brand (quote it, pass it to
produkto-brand-facts). One look is reported as one look, not as a pattern.

**Four groups for each page:**
- **Cited and fine:** AI impressions, cited in most checks, outcomes steady or up even if clicks fell.
  Leave it alone, or refresh facts only.
- **Shown but not cited:** an AI answer appears, the page sits on the first results page, yet the
  links in the answer go elsewhere. Most often the page never states the answer plainly in one place, or misses follow-up questions
  that other pages cover. Do next: produkto-page-review, and produkto-lists for the cited outside pages.
  Not on page one at all: normal search work comes first.
- **Simple answers losing clicks:** definitions, conversions, basic how-tos the AI answer covers in full;
  clicks down, impressions steady. If it feeds outcomes, turn it into something a summary can't replace
  (a tool, own data, a template, real testing, current prices), or fold it into a better page on the same
  subject. If it never led to an outcome, stop judging it on clicks.
- **Not affected:** no AI feature on its main searches. Whatever moved it, it wasn't this (part 3).

**Can the page be cited?** Indexed, with this page as Google's chosen main address (URL Inspection);
no `nosnippet`, `max-snippet:0` or a wrapping `data-nosnippet` on the answer; the property set to include
AI features (check each child property too); structured data that matches what the page visibly shows;
the answer present in the HTML Google renders, visible without clicking, signing in or accepting a
cookie banner. The
`Google-Extended` robots line does not affect AI Overviews or AI Mode. No special file or markup makes a
page eligible.

**Staying in or opting out.** Default: stay in, because opting out removes the brand and the AI answer
uses someone else. Only consider it when the content itself is the product and the data shows the summary
replacing visits with no gain in outcomes. Narrowest tool first: `data-nosnippet` on one passage,
`max-snippet` on a template, `nosnippet` on a page, then excluding a property in Search Console settings.
Never shut Googlebot out, and never mark a page `noindex`, just to keep it out of AI answers. Any test: one folder for 6-8 weeks against a
similar folder left alone. The owner decides; you draft.

## Part 2. Bing Webmaster Tools, AI performance

Covers Microsoft Copilot, the AI summaries shown on Bing's results pages, and a few partner products (public preview since February 2026).
Read total citations, cited pages per day, citations by page, and grounding queries: a sample of the
generalised searches the AI ran, not people's exact words. Newer views add intent, topic, citation share
per grounding query (how many of the citations for that query point to the brand) and a way to compare
two periods.
No clicks and no competitor names. History is limited to the preset ranges, so export every month and
keep the files: that is the trend.

## Part 3. What rose, what dropped, and why

Starting points (adjust to the site's size):
- searches at positions 11-20 with real impressions and a fit with what the brand sells: close to page 1
- many impressions but almost no clicks: the title or snippet doesn't tempt, or an AI answer covers it
- a high click rate on few impressions: worth spreading (links from other pages, more coverage)
- a move of 5 or more positions on a normal search; 10 or more on the biggest searches
- visits or outcomes up or down by about a quarter on a solid base
- a relevant search that wasn't there last period: the words customers use
- clicks or impressions falling for two periods in a row on a page that used to be steady

Likely causes to test, in this order: a tracking change (analytics moved without search data moving); a
technical problem (sudden impressions drop, page excluded, redirect or canonical issue: produkto-site-health);
a Google update or manual action (check Google's search status dashboard and Search Console's manual
actions and security reports); normal noise after a redirect or big edit (wait 2-4 weeks); the season; the
results page changed (forums, videos or an AI Overview now on top); the page no longer matches the
search; two of the brand's pages splitting one search; content gone stale; a weak title or description.

For each finding write: the page, the search or group, the figures now and before, why it matters, the
likely cause, confidence, the action and its Produkto skill, and whether it is new, repeated from last
month, or already on the to-do list. Never repeat last month's finding as new.

## Part 4. Server logs (optional)

AI systems fetch a page before citing it, and logs also catch assistants that pass no referrer. Sort the
hits into three kinds: building a search index (Googlebot, bingbot, PerplexityBot, OAI-SearchBot,
Claude-SearchBot), fetches
made for a user in the moment (ChatGPT-User, Claude-User, Perplexity-User), and training (GPTBot,
ClaudeBot and similar). Providers rename bots, so check each one's crawler page first. Count only hits
whose address matches the ranges the provider publishes (or passes a reverse DNS check); keep the rest
as "unverified". User-triggered fetches per page per month are the closest sign that people asked an AI
about that page. Never turn fetches into visits. Googlebot can't be split between search and AI. Blocks
or challenge pages served to verified bots go to produkto-site-health. Report totals only, never raw lines
with IP addresses.

## google-pages.md layout
```
# Google AI answers by page: <site>, <date>
Data: <date range>, <country>, <how exported>; AI report from <first date>; spot checks <n> searches on <dates>
| Page | Group | AI impressions (3 mo) | Clicks vs last year | Outcomes vs last year | AI Overview cited | AI Mode cited | Action |
## Eligibility problems
## Stay in or opt out
## Could not check
```
