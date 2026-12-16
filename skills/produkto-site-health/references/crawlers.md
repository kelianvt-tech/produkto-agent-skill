# Crawlers, robots.txt, firewalls, agents, llms.txt

Crawler names and how each company treats robots.txt change. Before relying on a row below, open that
company's own crawler page and note the date you read it.

## The bots
| Token in robots.txt | Company | Kind | What it's for |
|---|---|---|---|
| `Googlebot` | Google | search | Google Search, AI Overviews and AI Mode all come from it |
| `Bingbot` | Microsoft | search | Bing and Copilot |
| `OAI-SearchBot` | OpenAI | search | ChatGPT search and shopping |
| `Claude-SearchBot` | Anthropic | search | Claude's search |
| `PerplexityBot` | Perplexity | search | Perplexity's index |
| `ChatGPT-User` | OpenAI | user fetch | ChatGPT opening a page a person asked about |
| `Claude-User` | Anthropic | user fetch | the same, for Claude |
| `Perplexity-User` | Perplexity | user fetch | the same, for Perplexity |
| Google's user-triggered fetchers | Google | user fetch | see Google's list of crawlers and fetchers |
| `GPTBot` | OpenAI | training | model training |
| `ClaudeBot` | Anthropic | training | model training |
| `CCBot` | Common Crawl | training | an open crawl many training sets use |
| `Google-Extended` | Google | training control | a setting, not a crawler: Gemini apps and model training; Google Search and AI Overviews are unaffected |
| `Applebot-Extended` | Apple | training control | a setting, not a crawler: Apple's model training, not Siri or Safari results |

What the companies say about robots.txt: their search and training crawlers follow it. Several say their
user fetchers may not, because a person asked for that page. Real enforcement of a block lives in the
firewall, matched on the IP ranges each company publishes.

Blocking a training crawler (GPTBot, ClaudeBot) does not, by those companies' own docs, take the site out
of their search answers, which use a different bot. Blocking `Google-Extended` does stop Gemini apps from
using the site for grounding.

## Reading robots.txt
- Fetch the live file over HTTPS for each host, not the copy in a code repository: CDNs and platforms can
  add their own lines. It should answer 200 as plain text. For Google a 404 means "no rules", but a server
  error or a 429 may make Google stop crawling the entire site for a while.
- A bot obeys only its most specific matching group. If robots.txt has a group just for GPTBot, GPTBot
  reads only that group and skips the `*` rules, so copy into it any `*` rules it should still follow.
- Paths match from the start: `Disallow: /blog` blocks `/blog-sale` too. Check each rule against real
  URLs. The longest matching rule wins; on a tie, the allowing one.
- Google ignores `Crawl-delay` and `noindex` lines in robots.txt.
- Look for lines you didn't write (CDN-managed blocks, `Content-Signal` lines) and leftovers from staging.
- Blocking cart, checkout, account, admin and internal search is right.
- Shopify: robots.txt is edited in the theme through `robots.txt.liquid` (Online Store > Themes > Edit
  code). Other platforms: a file at the site root, a setting, or an SEO plugin.

## Draft for "found in AI search, no training" (adapt to the owner's choice)
Keep every rule the existing groups still need, and comment each change.
```
# Training only. Search and user fetchers stay allowed through the * group below.
User-agent: CCBot
User-agent: GPTBot
User-agent: Applebot-Extended
User-agent: ClaudeBot
# Remove the next line if being used by Gemini apps matters more than opting out of its training.
User-agent: Google-Extended
Disallow: /

# Everyone else, AI search crawlers included.
User-agent: *
Disallow: /cart
Disallow: /checkout
Disallow: /account

Sitemap: https://<domain>/sitemap.xml
```
When the real concern is load on the server, not training, slow bots down at the CDN instead of blocking. Companies
take time to read a new robots.txt (often around a day): don't judge the change the same afternoon.

## Firewall and bot protection: where the owner looks
You can't test these from outside (ground rule 3). Ask the owner to check, for the last 30 days, whether
the real crawlers they want get through, and to send a screenshot:
- **Cloudflare:** Security > Events (filter by user agent or by verified bot), the Bots settings (Bot
  Fight Mode, the AI crawler blocking switch) and the AI crawler page in the dashboard if the plan has
  one. Allow wanted bots through the verified-bots category, not by name.
- **Other CDNs and hosts** (Fastly, Akamai, Vercel, Netlify, Sucuri, Wordfence): their bot management or
  firewall log, filtered by the crawler names in the table.
- **Shopify and other hosted platforms:** the platform runs its own protection the store can't change. If
  the domain also runs through the brand's own Cloudflare account (its name servers end in
  `ns.cloudflare.com`), check that account as well.
- **Server logs:** group 30 days by user agent and status. Wanted bots getting 403, 429, 503 or a
  challenge page: `Fix now`. A 403 for a training bot is expected when blocking it was the choice. Check odd hits
  against the company's published IP ranges: fake "GPTBot" traffic is common.

## Browsing agents
On pricing, contact or signup, and checkout, with the DevTools accessibility tree or Lighthouse:
- every button and link has a readable name (icon-only buttons need a label): `Fix now` on signup and
  checkout, `Fix next` elsewhere
- each form field has a proper `<label>` (a placeholder isn't one), and errors are written out in text
- actions use real `<button>`, `<a href>`, `<select>`, `<input>`; a clickable `div` is invisible as a
  control
- prices readable as text: plan or product, price, currency, billing period, what's included; a monthly /
  yearly switch keeps both prices in the page
- the core steps work without hovering, dragging or endless scrolling; no CAPTCHA on pages that only
  show content
- headings in order, `main` and `nav` landmarks, named dialogs
- key states have their own URL; a renamed page gets one 301 to the new address

## llms.txt
A Markdown file at `/llms.txt` (proposal and format at llmstxt.org): an H1 with the brand name (the only
required part), a `>` summary line, then `##` sections of `- [Title](url): one-line note`. A section
called "Optional" holds links an agent may skip. Keep it to tens of links, generated from the same source
as the pages, no marketing claims. `llms-full.txt` (everything in one file) is a convention, not part of
the proposal; skip it unless the docs are small and stable. After 30-60 days, check the logs to see if
anything fetches it. Shopify can't take a file at the root directly: serve it through a page template or
an app.

Draft shape:
```
# <Brand name>

> <one or two sentences in the brand's own words: what it sells or does, for whom, what sets it apart>

## Main pages
- [<Product or service>](<url>): <one line from that page>

## Help and policies
- [Shipping](<url>): <one line>
- [Returns](<url>): <one line>

## Optional
- [<Guide>](<url>)
```
Markdown copies of pages (`/page.md`) are only worth it for docs-heavy sites. They carry the same facts as
the HTML and send `X-Robots-Tag: noindex` or a canonical header so they don't compete in search.
