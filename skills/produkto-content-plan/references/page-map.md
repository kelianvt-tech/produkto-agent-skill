# Page map: which searches share a page

Google has already told you which searches one page can cover: it shows the same pages for them. Go by
that, not by how similar the words look. Two phrases that differ by one word can need two pages (one
brings up calculators, the other brings up guides), and two that sound nothing alike can be one page.

## Collect
- For every search: its top 10 normal results, all from one country, language and device, all gathered
  in the same short window, because results shift. Leave out ads, the AI Overview, "People also ask" and
  video or image rows.
- Compare full page addresses once tidied (http or https, www, trailing slash, tracking tags), not just
  site names.
- Note each search's main page type (for example a guide, a list, a product or category page, a tool, a
  comparison, a forum thread, a video, a local business) and the boxes Google adds. Stage 6 uses these.
- By hand, 30 to 50 searches is a fair batch. With a longer list, read results for the most valuable 30
  and sort the others by intent alone, flagged as low confidence.

## The rule
- **4 or more of the same pages in both top 10s:** one page.
- **2 or 3 in common:** related. Normally separate pages in the same cluster; let intent decide.
- **0 or 1 in common:** separate pages.

Why four: one or two results in common are often just a giant site that appears whatever you search in
that field (Wikipedia, Reddit, a big marketplace), so a lower bar would glue different jobs together. Drop to 3
when results pages carry few normal results or nearly nothing repeats; raise to 5 when a couple of giant
sites crowd almost every result. Write down the bar you used and why.

## Grouping
1. **Clean the list.** Remove repeats, anything off topic, searches for other companies' names or logins,
   and anything the brand can't honestly serve.
2. **Order it** by value to the business first, demand second.
3. **Seed a group** with the top search left. Add every remaining search that meets the bar when
   compared with that seed. Compare with the seed only: A matching B and B matching C does not make A and
   C one page.
4. **Split off** any member whose results are a different page type from the seed's.
5. **Repeat** with the next search left over. When most searches end up in groups of one, the searches
   are mostly rare, specific ones, or the bar is set too high; say which.
6. **No results data?** Group by the same topic, the same intent and the same kind of extra word (best,
   vs, alternatives, price, how to, near me), mark it low confidence, and check the results for the most
   valuable groups before any writing starts.

Label each group: main search (picked by business value and fit, then demand), other searches, intent,
page type, buyer stage, demand and its source. Don't add the demand of close variants together; many
tools already count them as one.

## Clusters
- **Hub:** in each topic, pick the group that Google answers with broad overview or category-style pages
  and that matters most to the business. It has to answer the broad search itself, not just point elsewhere.
  Typically: a category page for a store, a product or use-case page for software, the service page for a
  service business.
- **Supporting pages:** the narrower questions, uses, comparisons and how-tos around it.
- One hub with a single supporting page is not worth calling a cluster; join it to the closest one. Once a
  hub has more than about 25 supporting pages, split it with sub-hubs.

## Match each group to a page
Find the page that ranks for it or aims at it (Search Console, the inventory, a `site:` search) and pick
one: **create**, **improve** (it ranks below the top 5, or it's tired), **merge** (two pages serve one
group: stage 5), **retarget** (wrong page type: stage 6) or **leave** (top 3 and bringing customers).

Two cross-checks:
- One existing page already collecting impressions for searches in two different groups means Google
  links those groups. Think again before planning a second page.
- A narrow post ranking for the hub's search stays where it is; plan the cluster around it. Moving that
  ranking to a new hub is a merge decision with its own risks.

## Links inside a cluster
- The hub links to each supporting page from its text, with a sentence of context and anchor words that
  say what's there.
- Every supporting page points up to the hub once, near the top.
- Supporting pages link to each other only where a reader would naturally go next, two or three at most.
- Pages for people ready to buy link to the money page (product, pricing, category, contact).
- If the topic matters, the hub can be reached from the main menu or category structure. Don't move pages
  into new folders for neatness: a redirect is a risk with nothing to gain.

## Before you hand it back
Each search sits in one group only; no two planned pages share a main search; no group mixes page types;
every supporting page links to its hub; every "create" was checked against the pages that exist.

## Format of `page-map.md`
```
Bar used: <n> shared results with the seed, because <...>   Results gathered: <dates, country, device>
## Cluster: <topic>
- Hub: "<main search>" (+ n others) | intent | page type | <address or slug> | action | priority
- Supporting: "<main search>" | ... | evidence: <n> of 10 in common with its seed, <n> with the hub (label)
- Links: hub -> each supporting page; each -> hub; <a> -> <b>; <buying pages> -> <money page>
## Page plan, in order
## Searches left out, and why
```
