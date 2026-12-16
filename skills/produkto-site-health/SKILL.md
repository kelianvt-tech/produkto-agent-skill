---
name: produkto-site-health
description: Checks whether AI crawlers, AI browsing agents and Google can reach, read and index a brand's site, using free tools only. Covers robots.txt rules bot by bot (search crawlers versus training crawlers), firewall and bot-protection blocks, text that only appears after JavaScript, llms.txt, indexing, canonicals, redirects, speed on a phone, sitemaps, and a before/after snapshot of key pages around a theme, platform or app change. Use when someone asks "can ChatGPT read our site", "should we block GPTBot", "is Cloudflare blocking AI", "why is this page not indexed", "check our robots.txt", "check our sitemap", "do we need llms.txt", "is our site fast enough" or "did the new theme break anything".
---

# Produkto site health

Before any assistant can name a brand's pages, its crawler has to fetch them, read the text and, for
Google and Bing, keep them in the index. This skill finds what stops that, ranks it, and drafts the fixes.
It answers four questions in order: **can they reach it, can they read it, can they index it, is the right
URL chosen**, then **is it fast on a phone**, plus a snapshot to catch damage when the site changes.

Getting in is the floor, not the win. A site every crawler can read still needs other sites to talk about
it before AI recommends it: that work is in **produkto-lists**, **produkto-reviews** and
**produkto-community**.

## When to use it / not

Use it for: crawler access, robots.txt, firewalls and bot protection, JavaScript-only content, browsing
agents getting stuck, llms.txt, pages missing from Google, canonicals, redirects, Core Web Vitals,
sitemaps, and before/after checks around a redesign, a new theme, a platform move or new apps.

Not for:
- product feeds, Merchant Center, Product markup, filter and variant URLs, images: **produkto-shopping**
- one page's wording or titles: **produkto-page-review**
- country and language versions and hreflang: **produkto-international**
- whether traffic from AI or Google moved: **produkto-results**
- whether AI answers name the brand at all: **produkto-agent**

## What you need

**Required:** the site address plus any subdomain with public pages (www, shop, blog, help, docs); 5-10 key
URLs (home, the main product or service pages, pricing, a guide, contact or signup, checkout if any); and
the owner's choice on AI *training* (allow, block, not decided). Training is a business and legal call;
never decide it for them.

**Helpful:** Google Search Console (Page indexing, URL Inspection, Core Web Vitals, Crawl stats,
Sitemaps, robots.txt report), Bing Webmaster Tools, the CDN or firewall dashboard (Cloudflare, Fastly,
Akamai, Vercel, Netlify, the platform's own), 30 days of server or CDN logs, the platform and its apps.

**With no access to anything:** open `/robots.txt` on each host in a browser, read each key page's source
(`view-source:`) and the same page with JavaScript off, follow redirects in DevTools > Network with
"Preserve log" on, run the Rich Results Test (shows the HTML Google renders, for any public URL) and
PageSpeed Insights. Write "not checked" for what needs the owner's accounts, and what would confirm it.

If the entry skill ran, start from `produkto/<domain>/site-check.md` and `site-check.json`. If not, run
the entry skill's checker yourself (step 1).

## Ground rules

1. **Three kinds of AI bot, three decisions.** Search crawlers build the indexes answers come from,
   user fetchers open a page because someone asked an assistant, training crawlers collect data for
   models. A brand that wants to be found lets the first two in; training is the owner's choice.
2. **Never block Googlebot or Bingbot to stay out of AI.** That removes the site from search. Google and
   Bing have their own controls for their AI features (step 7).
3. **You can't test a firewall by pretending to be a crawler.** Many blocks are keyed on verified bot
   networks, not on the name a request claims. Sending a crawler's name from your own machine shows
   nothing reliable. The proof is in the CDN's logs or firewall events for the real bot. Never label a
   spoofed test as seen.
4. **Same content for bots and people.** Markdown copies, llms.txt and anything served to crawlers say
   what the HTML says. Different claims for bots is cloaking.
5. **llms.txt is optional and unproven.** It is cheap. There is no public evidence the major assistants
   use it to choose what to recommend, and Google has said its Search doesn't use it. Present it as low
   cost housekeeping, low on the plan.
6. **Files only.** You draft robots.txt, redirect lists and settings changes. You never change robots.txt,
   firewall rules, headers, the sitemap or Search Console. One wrong robots line can drop a whole site:
   the owner applies each change after reading it.
7. **Biggest reach first.** A sitewide block outranks every slow page; a template problem outranks one
   URL. No em dashes, no promised results, plain words.

## Steps

1. **Run the quick check.** From the entry skill:
   `python3 ../produkto-agent/scripts/site_check.py <site-url> produkto/<domain>` (the path is relative
   to this skill's folder). It reads robots.txt for the main AI and search crawlers, the homepage for a
   noindex and for how much text arrives without JavaScript, the sitemap and `/llms.txt`, and writes
   `site-check.md`. It tests a few store-style paths; also test the brand's own key paths by hand in step 2.

2. **Read robots.txt on every host, bot by bot.** Each subdomain has its own file. Follow
   `references/crawlers.md`: the file's status code, leftovers from a staging site (`Disallow: /`), CSS,
   script or image folders that pages need, rules that block more than meant (a rule for `/blog` also
   catches `/blog-sale`), and the trap that a bot with its own group stops reading the `*` group. Fill the
   bot table (what robots.txt says for each crawler on each key URL) and write a draft robots.txt that
   matches the owner's training choice.

3. **Check the firewall and other silent blocks.** robots.txt can allow a bot the firewall then refuses.
   Ask the owner to look at the CDN's bot settings and its logs or security events for the real crawlers,
   as listed in `references/crawlers.md` per provider. Also look for: consent or cookie walls that replace
   the page, login walls on pricing or docs, redirects by visitor country (most AI crawlers fetch from US
   addresses), and `noindex` or `nosnippet` sent as an `X-Robots-Tag` header.

4. **Can they read it: the text test.** For each key URL, read the raw HTML (view-source, or the
   `site-check` text count) and search it for the main heading, the product or service name, the price,
   the main facts and the internal links. Then compare with what Google renders (Search Console URL
   Inspection, or the Rich Results Test's "view tested page"). Facts that only appear after scripts run:
   Google usually gets them later, many AI crawlers never do. That is `Fix now` on the pages the brand
   wants quoted; the fix is to have the server send those templates' text ready-made (server or static
   rendering). Content behind a click or a
   choice isn't read; content in tabs that's already in the HTML is fine. Check the phone version has the
   same main content as the desktop one (Google indexes the phone version).

5. **Can a browsing agent use it.** Agents that click through a site for a person read it much like a
   screen reader. Use Chrome DevTools' accessibility tree and Lighthouse's accessibility audit on the
   pricing page, contact or signup, and checkout. Checks in `references/crawlers.md`: buttons with names,
   real form labels, real links and buttons, prices as text, nothing essential behind hover or drag.

6. **Status codes and redirects.** Every URL meant for search answers 200 directly (check what the
   server sends, not where the browser lands). Look for errors on public pages, firewall 401/403s,
   "soft 404s" (a page that looks missing but answers 200), redirect chains and loops, temporary (302)
   redirects used for permanent moves, and `http`/`https`, `www`/no-`www`, slash and capital-letter
   versions that don't all end on one address. Details in `references/indexing.md`.

7. **Can they index it.** Read meta robots and the `X-Robots-Tag` header on each template. A `noindex` on
   a page meant to rank is `Fix now`. `nosnippet` also keeps the text out of Google's AI Overviews and AI
   Mode, and so does excluding the site in Search Console's generative AI setting: check both if AI
   visibility vanished. Then read Search Console's Page indexing reasons, naming the likely cause of each
   large bucket before suggesting anything (`references/indexing.md`). Many "not indexed" pages are meant
   to be out (filters, internal search, true duplicates): ask before calling those bugs.

8. **Is the right URL chosen.** Each indexable page has one canonical (the address Google treats as the
   main one) in the `<head>`, absolute, naming itself unless the page really is a copy of another. Check the
   canonical, the sitemap entry, internal links and redirect targets all name the same URL. Problems and
   labels in `references/indexing.md`.

9. **Fast on a phone.** Start with field data (real visitors): Search Console's Core Web Vitals report or
   the top block of PageSpeed Insights, for the templates that matter, not only the home page. Google's
   "good" lines: LCP (main content shown) 2.5 seconds or less, INP (response to a tap) 200 ms or less,
   CLS (layout jumping) 0.1 or less. No field data means "not enough data", never a pass. Name the cause
   per template. Images are handled in **produkto-shopping**.

10. **Sitemaps.** Find every sitemap (robots.txt, Search Console, the platform's default address) and
    check each one lists only URLs that answer 200, are indexable, canonical to themselves and meant for
    search. Then what's missing, whether `lastmod` dates can be trusted, and sitemap vs indexed counts.
    Follow `references/sitemaps.md`.

11. **llms.txt: decide, honestly.** Using rule 5, give a verdict: add (more likely worth it for brands
    with large docs or help centres), don't bother, or already fine. If adding, draft it with the format
    in `references/crawlers.md`, curated and with no marketing claims.

12. **Snapshot before and after a change.** When a new theme, platform, app or redesign is coming (or
    just shipped), follow `references/snapshot.md`: pick the key URLs, run
    `python3 scripts/snapshot.py take urls.txt before.json` before the change and
    `take` + `compare` after it, triage what changed, and write a Search Console watch list for the next
    four weeks. With no baseline taken before the change, say clearly that the comparison can't show
    damage that is already live.

## What you hand back

All in `produkto/<domain>/site-health/` (create it):

- `site-health.md`: three lines at the top (what I found, what matters most, what to do first); the bot
  table (bot, kind, robots.txt says, firewall gives: from logs or "not checked", recommended); findings
  under can they reach it / read it / index it / is the right URL chosen / fast on a phone, each with a
  label (`Leave it`, `Worth doing`, `Fix next` or `Fix now`), example URLs or the template, evidence (seen,
  from a tool, or inferred) and the exact change plus how to confirm it; browsing-agent fixes; the
  sitemap findings; the llms.txt verdict; "looks wrong, leave it"; what you could not check.
- `robots-draft.txt`: the proposed file for each host, a comment on every changed line.
- `llms-draft.txt` if the verdict is to add one.
- `snapshot/` when step 12 ran: `urls.txt`, `before.json`, `after.json`, `changes.md` and the watch list.
- End `site-health.md` with **Next**: **produkto-agent** to measure whether AI names the brand once
  crawlers get in, **produkto-shopping** for markup and images, **produkto-page-review** for pages that are
  readable but say little.

## Stop and ask the owner if

- Googlebot or Bingbot is blocked sitewide, or robots.txt or the homepage returns a server error. Report
  that first, as an outage, before anything about AI.
- The training choice isn't made, or content is licensed, paywalled or under contract.
- What you fetch comes back as a challenge page or a login screen. Tell the owner, and don't judge the
  site from that page.
- It's unclear which pages the owner wants in search. Ask, rather than treating excluded pages as
  mistakes.
- A sitemap includes test-site, localhost or another business's addresses: tell the owner straight away.
- Any change would touch robots.txt, redirects, the firewall, headers or Search Console. Draft it; the
  owner applies it.
- A site move or domain change is under way. Take a snapshot first and tell the owner a move needs its
  own redirect plan, which this skill doesn't cover.
