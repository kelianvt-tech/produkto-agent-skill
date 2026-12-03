# PLAN.md: one ranked to-do

Order (first matches first):
1. **Anything that blocks AI from reading the store** (crawler blocks, noindex).
2. **The store's own pages AI already cites or names**: make them say clearly what the product is.
3. **Product pages for winnable questions where the store is named sometimes or close**: the fixes.
4. **The cited lists and pages on winnable questions that don't name the store**: the pitches, small
   sites first.
5. **Articles for winnable questions no product page answers.**
6. **Product data, reviews, shopping feeds.**
7. **Housekeeping** (llms.txt, sitemap).
8. **Questions one big brand owns:** don't chase these first. Note which narrower questions to aim at instead.

Each line:
```
- [ ] <what to do> - why: <evidence from this run, e.g. "cited in 4 of 16 answers, names 3 competitors, not you">
      draft: fixes/<file>   time: ~<minutes>
```
Start the file with 4 lines: named in X of Y answers, who's named most instead, the 3 things to do first,
and how it was measured (web search, once, on <date>). Under 60 lines. Plain words, no jargon.
