# Getting the data for free

Everything this skill needs can come from free sources. Write down where each number came from and
the date range next to it.

## Google Search Console
- **Performance export:** Performance > Search results > set the date to the last 3 months > Compare
  with the previous 3 > Export. You get separate tabs for Queries and Pages. Enough for stage 2.
- **Searches close to page one:** sort Queries by Position and keep 11 to 30 with real impressions.
- **Shown but not clicked:** sort by Impressions and look for rows with plenty of impressions, a CTR
  (click rate) under about 1% and only a handful of clicks. Adjust for the site's size.
- **Long and question searches:** Query filter > Custom (regex). Seven words or more:
  `^\S+(\s+\S+){6,}$`. Starts like a question: `^(how|what|which|why|who|when|is|are|can|does|should)\b`.
  These look most like the prompts people type into AI.
- **Search and page on the same row** (needed for competing pages): the normal export can't do it.
  Free routes:
  - Filter Query to one exact search, then open the Pages tab: every page listed was shown for it.
    Do this for the 20 to 50 searches that matter most. Or the reverse: filter one page, read its
    Queries tab.
  - Looker Studio's free Search Console connector, "URL impression" table, with query, landing page
    and date. Export it to a sheet. This also shows week by week which page led for a search.
- **Indexing:** Pages report (which addresses are indexed or excluded) and URL Inspection (last crawl,
  the main copy Google chose).
- **Links:** the Links report lists top linked pages and the sites linking.
- **AI features:** if the property has the generative AI report, note which pages get impressions
  there.

## Bing Webmaster Tools
- **Keyword Research:** free. Type a search and the country; it shows estimated demand and related
  searches. Use it for demand when there's no other source, labelled `measured` (Bing's estimate).
- **AI Performance:** where available, the searches Copilot used to find pages it cited (grounding
  searches) and which pages were cited. They only cover what the site already wins, so use them to learn
  how the engine words its look-ups, not to find gaps.

## Google itself
- Search in a private window, signed out, set to the target country and language, on a phone-sized
  window. Copy the top 10 normal results (title, address, page type).
- **Autocomplete:** type the head term plus a space, then plus each letter, and note the suggestions.
- **People also ask:** expand it; each click loads more questions. Copy them word for word.
- **People also search for** and related searches at the bottom of the page.
- **Google Trends:** direction and seasons, not volume.
- **Keyword Planner:** needs a Google Ads account but no spend. Its numbers come as ranges; label them so.
- If a page shows a bot check, stop and ask the owner for a screenshot. Never try to get past it.

## The AI apps
Put the buyer question to ChatGPT (search switched on), Perplexity, Gemini and Google AI Mode, each in
a private window, twice, or have the owner do it and paste the answers back. Note the topics and criteria
that come back across runs, the sites cited, and any searches the app shows it ran. If produkto-agent
already ran, `answers.jsonl` holds the cited addresses.

## GA4
Reports > Engagement > Landing page, with the conversion (key event) column. Shows which pages bring
sign-ups, leads or orders.

## Optional
A paid keyword tool gives volume and difficulty faster if the brand already pays for one. Label its
numbers as the tool's estimates. Nothing in this skill needs it.
