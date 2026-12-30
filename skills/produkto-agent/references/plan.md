# PLAN.md: a 90-day plan with one ranked to-do

## Top of the file (5 lines)
1. Mentioned in X of Y discovery answers, recommended in X of Y if labelled, on <assistants>, <date>.
2. Who is named most instead.
3. The 3 things to do first.
4. Where the company stands: **new** (little search data, mostly searched by its own name), **growing**
   (some searches that do not use its name reach a few pages), **established** (those searches reach many
   pages). Say what you based it on; with no Search Console, say "unknown".
5. How it was measured, and that one run is a hint, not a ranking.

## Order of the to-do (first match goes first)
1. **Anything that stops AI or Google reading the site**: crawler blocks, noindex, the page text only
   appearing after scripts run. (produkto-site-health)
2. **AI saying something untrue about the company**, fixed at the page that says them. (produkto-brand-facts)
3. **The outside pages AI cites on money prompts that don't name the company**: pitches and corrections,
   small sites first. (produkto-lists)
4. **Review sites, videos and threads in the source map.** (produkto-reviews, produkto-youtube,
   produkto-community)
5. **Pages that are cited but not recommended**, or miss the facts a winnable prompt needs.
   (produkto-page-review; produkto-shopping for product data)
6. **Missing pages for winnable prompts**: guides, comparisons, alternatives. (produkto-content-plan,
   then produkto-writer)
7. **Product data and shopping feeds** (only when a shop was detected). (produkto-shopping)
8. **Housekeeping**: sitemap, llms.txt if wanted. (produkto-site-health)
9. **Questions one big brand owns**: don't chase first; name the narrower question to aim at instead.

Each line:
```
- [ ] <what to do> - why: <evidence from this run, e.g. "cited in 4 of 18 answers, names 3 competitors, not you">
      draft: fixes/<file>   time: ~<hours>   full version: <produkto skill>
```

## Fit the hours
Ask (or assume, and say so) how many hours a week the owner has. Spread the to-do over three months and
keep each week under about 80% of those hours:
- **Month 1:** the blocks and wrong facts, the first pitches, the measurement baseline.
- **Month 2:** more pitches and reviews, the first missing pages, page fixes on linked-not-recommended pages.
- **Month 3:** supporting guides, refreshes from what the first re-check showed, and a review of what moved.

## Not yet
3 to 5 things that look tempting but should wait, each with the trigger that makes it worth doing:
template pages at scale (only with a real repeatable search pattern and unique facts per page), new
countries or languages (once the main market is working), big head terms owned by large publishers, a redesign,
buying links (never), llms.txt (only if there's a concrete reason).

## Measure (repeat monthly)
- The same questions, same assistants, same country, same number of runs: named rate, linked rate, who
  else is named. (produkto-results)
- If they have the tools: Search Console impressions and clicks on the mapped pages, its AI features
  report, Bing's AI performance report, AI referral visits in analytics.
- Directions, not promises ("named more often on the money questions"). A change counts only when it holds
  over two runs.

## Before you save it
Re-read it as a sceptic: every line traces to evidence from this run, every number came from somewhere, the
weekly hours fit, the "not yet" list exists. Plain words, no jargon, under 80 lines.
