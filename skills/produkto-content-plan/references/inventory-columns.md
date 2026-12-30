# Inventory columns (`inventory.csv`)

One row per page. Leave a cell blank when you don't know. Never overwrite something the owner wrote
(purpose, priority, notes) unless fresh evidence clearly says otherwise, and then say so in `inventory.md`.

| Column | What goes in it |
|---|---|
| url | The address as Google should see it, without tracking tags |
| main_copy | The canonical (the address Google treats as the main one) if different |
| language | Language and country the page is for |
| section | home, product, service, category, landing, comparison, guide, blog, help, pricing, about, policy, other |
| status | live, redirected, noindex (kept out of Google on purpose), 404, unknown |
| title | The `<title>` text |
| description | The meta description |
| h1 | The main heading |
| markup | Structured data types found in the page source (Product, Organization, Article, BreadcrumbList...) |
| published / updated | Dates shown on the page or in the CMS |
| purpose | What the page is for, in one line |
| main_search | The search it should rank for |
| other_searches | Searches Search Console shows it getting impressions for |
| intent | research, weigh options, purchase, visit in person, contact the brand, get help using it |
| buyer_stage | knows the problem, looking at options, comparing, ready to act, existing customer |
| next_click | What the page asks the reader to do next (buy, book, contact, compare, nothing) |
| buyer_questions | Which buyer questions from `questions.md` it should answer |
| clicks / impressions / ctr / position | From Search Console, with the date range in `inventory.md` |
| conversions | From GA4, if available |
| links_in | Pages that link to it, if known |
| flags | stale, thin, no next click, duplicate job, wrong page type, missing markup, orphan (nothing links to it) |
| action | keep, improve, merge, link, retarget, new supporting page, watch, skip, needs the owner |
| priority | do first, do next, later, skip |
| last_checked | Date you read the page |
| notes | Anything unclear |

**If the brand sells products online:** add `price`, `in_stock` and `variants` for product pages, taken
from the page or `company.json` (older runs: `store.json`), so later stages can see which questions the catalog can answer.

## `inventory.md`
Three lines on top (Found, Biggest gap, First move), then: counts by section and
status, pages added or removed since the last run, the flags found (with labels), actions, pages that
need the owner, and what you couldn't check.
