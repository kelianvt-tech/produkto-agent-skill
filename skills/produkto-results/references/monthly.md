# The monthly file: layout to fill in

This is the layout the skill fills in for the owner each month, in `results/report-<YYYY-MM>.md`. Same
sections every month. Write the three opening lines last.

```
# AI and search results: <brand>, <month year>

**This month in one line:** <with counts>
**The one thing to notice:** <one line>
**Start with:** <one line>

## Outcomes
- Outcomes from the AI referral channel: <n> (<share of all outcomes>), by type: <...>, value: <...>
- "How did you hear about us?" answers naming an AI tool: <n> of <n>, by tool: <...>
- Times a customer or prospect mentioned AI to sales or support: <n>, e.g. "<quote>"

## Visits
- AI-referred sessions: <n> (<share of all sessions>); last 3 months: <n>; a year ago: <n, or "not tracked then">
- By source: ChatGPT <n> | Perplexity <n> | Gemini <n> | Copilot <n> | Claude <n> | other <n>
- Top landing pages: <page> | sessions <n> | outcomes <n> | outcome rate <x> (organic search: <y>)

## Visibility (none of these are clicks)
- Google AI impressions: Search <n>, Discover <n>; pages with the most: <...>
- Bing AI citations: <n>; most-cited pages: <...>; top grounding queries: <...>
- Repeat check of the buyer questions: named in <x> of <y> answers (last month <x> of <y>); questions that
  moved two checks running: <...>
- Server logs, verified only (if available): fetches made for users <n>, by provider; most-fetched pages

## Signals analytics can't count
- Searches for the brand name: impressions <n>, clicks <n>, vs last year <...>
- Direct visits landing on deep pages: <trend, low confidence>
- The floor in one line: "Analytics counted <n>; customers told us <m>; the true figure is probably above both."

## What moved and the likely cause
- <page or question> | now vs before | likely cause | confidence | new / repeated / already on the list

## Changes this month
- <date>: <change> (from changes.md), including any tracking or method change

## Fixes, in order
1. <Do now / Do next / When there's time> <what to do, where> | why | evidence | how next month shows it | skill: <produkto-...>

## Reviews that fell due
- <change from changes.md>: <moved / didn't move / mixed / too early / can't measure> | evidence

## Caveats
- AI Overview and AI Mode visits are mixed into Organic Search, so they are missing from the AI figures.
- Answers vary between runs; single questions are hints, totals are the picture.

## Could not check

## Next
- <which Produkto skill to run next, and why>
```

Rules for filling it in:
- Outcomes first, then visits, then visibility.
- Counts and 3-month totals for small numbers; a year-on-year line once a year of data exists.
- "After", never "because of", unless a controlled test was run.
- Lines with no data say "no data" rather than disappearing, so months stay comparable.
