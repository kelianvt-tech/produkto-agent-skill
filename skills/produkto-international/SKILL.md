---
name: produkto-international
description: Check or plan the country and language versions of a brand's site, so Google and AI assistants show each market the right version. Covers folders vs subdomains vs country domains, hreflang tags and their return links, the default version, canonicals per version, the language switcher, what the site's platform already does by itself (for example Shopify Markets), and a per-market check of what AI answers and Google show in that market's language. Use when someone asks about "hreflang errors", "the UK gets our US pages in Google", "ChatGPT links our US site to UK shoppers", "set up a Spanish site", "subfolder or country domain", "x-default", or launching in a new country.
---

# Produkto international

Many brands sell in more than one country or language, and buyers in each one should land on the version
meant for them: their language, their currency, their delivery terms. This skill checks how the site
handles that today, or plans it for a new market, then checks what AI assistants and Google actually show
in each market.

Two things to keep in mind from the start. Hreflang tags (code that tells search engines "this page also
exists in German, here") only pick between versions; they don't make a weak page win anywhere. And in a new
language, AI answers lean on that language's own lists, reviews and forums. Getting onto those (with
produkto-lists and produkto-reviews, run per market) usually matters more than any tag.

## When to use it, and when not

Use it when a brand has, or is about to have, more than one country or language version: visitors land on
the wrong one, Search Console treats regional pages as duplicates, a check reports hreflang errors, or the
owner is choosing how to set up a new market.

Use another Produkto skill for:
- finding what buyers search and ask in the new market, in its own language: **produkto-content-plan**;
- writing the local pages: **produkto-writer**;
- site-wide crawling, sitemaps and indexing problems: **produkto-site-health**;
- AI stating the wrong price or facts for a market because another site says so: **produkto-brand-facts**;
- the local lists, review sites, videos and threads AI reads in each market: **produkto-lists**,
  **produkto-reviews**, **produkto-youtube**, **produkto-community**;
- repeating the market check later to see what changed: **produkto-results**.

## What you need

**Required**
- The markets the brand really serves (a language, plus a country where it matters) and what changes
  between them: currency, prices, delivery, returns, legal text, range, support hours, language.
- The site address and the address of each version, or the ability to read pages, headers and sitemaps.

**Helpful**
- Google Search Console: the Performance report with a Country filter and its Pages tab, plus Page
  indexing (why some pages count as duplicates). Bing Webmaster Tools where Bing matters (it also feeds Copilot).
- The site's platform and any translation app or plugin in use.
- The buyer questions from `produkto/<domain>/questions.md`, and any keyword research per market.
- Someone in each market (staff, a customer, a friend) who can paste back AI answers and search results.

**With no access to anything:** it still works. Read each version's page source for its tags, follow
redirects with a plain fetch, and write the market check as a paste pack for the owner. Results you
couldn't see are "not checked".

## Ground rules

1. **The business decides the markets.** Tags only describe choices the brand has made. Agree the market
   list before checking anything.
2. **Never invent facts about a market.** Prices, delivery, legal text and search volumes come from the
   brand's pages, the owner or real data. Missing ones are `[ask: ...]` or "not checked".
3. **Each market's words in its own language.** Translating the English search list misses what locals
   type. Ask for, or research, the local wording (produkto-content-plan).
4. **Never force visitors by location.** Redirecting by IP address or browser language can hide versions
   from Googlebot, which mostly crawls from the US without a language preference. Suggest, don't force.
5. **Check what the platform does before adding anything.** Many platforms write the tags themselves; a
   second set added by hand drifts out of line with the first.
6. **Files only.** You draft fixes and plans. You never change templates, redirects, CDN rules, apps or
   the store. The owner or their developer does that.
7. **No promises.** Say what a fix does, not what traffic or AI mention it brings.
8. **No em dashes.** Explain each technical term the first time.

Priority labels: **Fix now** (a market can't reach or see its version), **Fix next** (the wrong version
shows, or signals conflict), **Worth doing**, **Leave it**.

## Steps

### 0. Set up
Make `produkto/<domain>/international/`. If the entry skill ran, read `store.json`, `questions.md`,
`answers.jsonl` and `site-check.md`. If not, read the homepage, the about page and one main product or
service page in each version yourself, and say so in the output.

### 1. Markets and versions
List each market on one line: language and country code, the address pattern, currency, what is different.
Flag: two or more markets served by the very same page; versions nobody stands behind (a long list of
auto-translated languages without customers, support or traffic); markets the brand serves that have no version. Confirm the
list with the owner.

### 2. The address setup
Compare what the brand uses with its plans, using `references/setup-and-tags.md` (the trade-offs of country
domains, folders, subdomains, and why language parameters or cookie-only switching fail). Don't recommend
moving an established setup just to tidy it: that is a migration with real risk.

### 3. What the platform already does
Find out the platform (page source, headers, the owner) and what it writes by itself: hreflang tags,
canonicals, a country or language selector, location redirects. Note which parts are automatic and which
need setting up. The reference has notes for common platforms.

**If the brand sells products online:** on Shopify, Markets handles market domains or folders, currency
and language, and writes hreflang tags for published languages and market addresses itself. Check those
tags instead of adding your own, check whether pages, blog posts and product text are actually translated
(untranslated parts show the main language), and look at how visitors are guided to their market.

### 4. Check the tags
Follow `references/setup-and-tags.md`: valid codes, each page listing itself and every equivalent, return
links in both directions, targets that load and are their own canonical, one address per code,
equivalent pages rather than every page pointing at a homepage, an optional `x-default` (the version for
everyone else, often a language picker or the main site). On a big site, check each page template plus a
sample per template.

### 5. Canonicals per version
Each version's canonical (the address Google treats as the main one) points at itself. When every version's canonical points at the main-language page, Google is being told to keep only
that one and ignore the rest: Fix now. Same-language regional
versions with identical text (for example US and UK English) may be folded together; give them real
differences (currency, prices, spelling, delivery, contact) or merge them.

### 6. One way of declaring tags
Tags can sit in the HTML head, in an HTTP header (for PDFs and other files), or in the XML sitemap. Use one
per set of pages. Two that disagree: Fix now. Also check nothing in the head (an image or iframe injected by
a script or widget) appears before the tags, because Google stops reading the head there.

### 7. Redirects and the switcher
Fetch every version with no cookies and no language preference. Each must load its own content. A version
you can only reach from inside the country: Fix now. The switcher should be plain links to the same page in
the other version (not to the homepage), remember a visitor's choice, and suggest rather than force.

### 8. Is each version really local?
Main text translated (not only menus and buttons), with currency, tax display, delivery, returns, payment
options, legal text, contact details, units, dates and spelling right for the market. Titles, descriptions
and headings written from that market's searches. Links inside a version stay in that version. Product
markup on store pages uses the market's currency and matches the visible price. Unreviewed machine
translation published in bulk is a quality risk: say so plainly.

### 9. What each market actually sees
Follow `references/market-check.md`. For each market, write 4 to 8 buyer questions in its language, the
way people there ask them, and a paste pack for ChatGPT, Perplexity, Google (AI Mode and normal results)
and Copilot, used from that country or with the region set. The owner or a local contact pastes the
answers back. Record per answer: is the brand named, which of its versions is linked, whether the price
and currency fit the market, and which local sites were cited. Add Search Console: per country, which
version gets the impressions.

### 10. Write it up
Fixes ordered by priority, each naming the markets, page types and address pairs it touches; the "wrong
version showing" table; and for a new market, the setup plan. Templates are in the references.

## With DataForSEO (optional, paid)

The owner pays DataForSEO per call, so follow the cost rules in `../produkto-agent/references/dataforseo.md` first (say the cost, wait for a
yes, log every call). Use the helper `../produkto-agent/scripts/dfs.py`.
- **Per market:** the same questions asked with each market's `location_code` and `language_code` in
  ChatGPT, Gemini and Google's AI results, and the Google top 10 per market, to see which version of the
  site each market is shown.

## What you hand back

All in `produkto/<domain>/international/`:
- `international.md`: three summary lines (in short, biggest issue, start with); the markets table; the
  setup and platform notes; fixes (problem, markets affected, evidence, exact fix at the template, app or
  sitemap level); the wrong-version table; Leave it; not checked; **Next**.
- `setup-plan.md` (new markets only): address setup, codes, tag pattern with `x-default`, where the tags
  live, switcher, redirect policy, local research still needed, launch checks.
- `market-check.md`: the questions per market, what each assistant and Google showed (once pasted back),
  local sites cited, and what that means.
- `paste-pack-<market>.md`, one per market, and the `answers/` folder for the pasted answers.

## Stop and ask the owner if

- The brand hasn't decided which markets it serves. Don't build tags for every translation that happens to
  exist.
- Location redirects keep you out of some versions. List the ones you loaded and the ones you didn't, and
  leave the tags of the unseen ones blank rather than guessed.
- You'd need a market's prices, delivery terms, legal text or local search wording and don't have them.
- A fix means changing redirects, location rules, CDN settings, apps or templates. Write the change; the
  owner or developer applies it.
- Nobody can paste back answers from a market. Mark that market "not checked" rather than guessing from
  another country.
