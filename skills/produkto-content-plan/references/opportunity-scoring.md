# Opportunity types and scoring

## One type per opportunity
| Type | What it means | Usual action |
|---|---|---|
| Close to page one | The site already sits at positions 11 to 30 for a search that fits the business | Improve the page that ranks |
| Shown, not clicked | Many impressions, few clicks, and the page does match the search | Title and description, via produkto-page-review |
| Tired page | Right page, but old facts, thin, or the answer is buried | Improve |
| Under-linked | A good page few other pages link to | Internal links, via produkto-page-review |
| Missing page | No page serves this intent | New page (brief) |
| Needs a landing page | A buying search that a blog post can't serve | Landing page (brief) |
| Needs a comparison page | "vs", "alternatives", "best for", pricing questions | Comparison page (brief) |
| Split search | Two of the brand's pages share one intent | Stage 5 |
| Other market | Demand in another language or country, with its own wording | produkto-international |
| Answered elsewhere | Google and AI answer it from reviews, lists, forums or videos | produkto-lists, produkto-reviews, produkto-community or produkto-youtube |
| Skip | Wrong fit, wrong intent, too broad, can't be won, or already covered | Nothing; write why |

Where the site already ranks 1 to 10, it's "defend", not a new page.

## Score: seven factors, 0 to 3 each (21 in total)
| Factor | 0 | 3 |
|---|---|---|
| Fit | Searchers would never buy from the brand | They need exactly what it sells |
| Proof | Only a guess | The brand's own Search Console, GA4 or AI answers show it |
| Demand | None seen | Clear impressions, Bing or Planner demand, or a buyer question AI is asked |
| Reach | Top 10 is all giant brands and marketplaces | Small sites, forums or weak pages rank, or the site is already close |
| Path to buying | Nothing to link to | The page leads straight to a product, service or contact page |
| Effort (easier = higher) | New design, data or tooling needed | A section or a few links |
| Safety (safer = higher) | Changes a page that already ranks well, or needs claims the brand can't back | No risk to what works |

Add the evidence label (`measured`, `observed`, `guessed`) and a confidence for each.

Priority from the score and the type:
- **Do first:** 15 or more, or any "answered elsewhere" item on a winnable buyer question (off-site comes first).
- **Do next:** 10 to 14.
- **Later:** 6 to 9.
- **Skip:** under 6, or any item with Fit 0.

## Each line in `opportunities.md`
```
### <n>. <search or group of searches>
- Type: <one type>   Score: <x>/21 (fit x, proof x, demand x, reach x, path x, effort x, safety x)
- Page: <existing address, or proposed slug>   Market: <country, language>
- Evidence: <facts, each with its label>
- Action: <improve / new / landing / comparison / merge / link / off-site / skip>   Priority: <...>
- Why it matters to the business: <one line>
- What not to do: <one line, e.g. "don't change the title of the page ranking 4th">
- Next: <Produkto skill>
```
End the file with "Already covered", "Not pursuing and why" and "Data that would raise confidence".

**If the brand sells products online:** product and category searches ("<type> for <need>",
"<type> under <price>") usually belong on a category page, not a blog post. A search where the results
are shopping rows and product pages is a category or product page job; send product data gaps to
produkto-shopping.
