# The ChatGPT business profile

Since 10 November 2026 OpenAI lets businesses claim a free profile inside ChatGPT, run from Business Hub
(chatgpt.com/business-hub). It is in beta, so screens and eligibility rules move; OpenAI's own help pages
often block automated reading, so ask the owner to confirm anything on screen that doesn't match this.

**Tell the owner first, in one sentence:** claiming lets them correct the basic details, shows a
verified mark, opens an insights page (citations of their site, profile views, clicks, the topics that
led people to them) and, where eligible, a Business Agent that answers customers' questions; OpenAI states
it does not lift the brand in ChatGPT's answers.

## A. Can they claim it?
- The claim must come from the owner or a person with authority to act for the business. Ask who.
- Type of business decides what's on offer. At launch only US online stores and US online services that
  qualify could switch on a Business Agent, and a physical venue could only take over a listing that
  already existed. Check OpenAI's current rules rather than trusting this line.
- Regulated or sensitive trades (alcohol, tobacco and other age-gated goods, health, money, betting) may
  be refused or delayed. Warn the owner before they collect paperwork.
- If somebody else holds the listing, the listing's own menu offers a way to dispute it; failing that,
  OpenAI support.

## B. Find the questions people really have about the brand
- Search Console, free: Performance report, last three months, filter on queries that contain the brand,
  sort by impressions, keep the top 15. A small brand may have only a few; that is fine.
- Type the brand into Google and write down the autocomplete endings (reviews, price, legit, near me).
- Don't make up search volumes. When Search Console hides a figure, write "too few to show".
- Rewrite those into 8 to 12 questions in a customer's own words. Merge them into the brand questions of
  the main skill so each one is asked once.

## C. Fix the website before writing the profile
ChatGPT trusts what the site says, so a profile that disagrees with the site loses. Collect:
- contradictions between pages (one page says 30-day returns, the FAQ says 14; a forgotten blog post
  still quotes last year's price)
- customer questions nothing on the site answers (shipping abroad, how to cancel, who to call)
- policies hidden where readers and crawlers can't easily read them: a downloadable file, a picture of
  text, the chat bubble, or only at checkout
For each: page, change, which question or claim it settles, priority.

## D. The profile itself
Every field is taken from the confirmed fact sheet and points back to its page.

| Field | Write |
|---|---|
| Website | the address the site actually settles on after redirects (www or not) |
| Short description | the one-liner from the fact sheet, word for word |
| Long description | about 50 to 80 words covering what it offers, the customer it serves, the area it serves and the single thing that makes it different; nothing the site doesn't say, no superlatives, no unstated numbers |
| Category | what a buyer would call it, never a tagline |
| Images | name the logo and cover files; the owner uploads |
| Delivery and returns (stores) | a faithful two-line summary of each policy with its page |

**If the brand sells products online:** products reach the profile through a feed file or, on Shopify,
by linking the store. The minimum fields a feed carries: price with currency (written like `20.00 USD`),
stock status, product name, its description, a unique id, the brand, the seller, the product page and an
image. At launch the standard file upload was offered for the US. Feeds in depth: produkto-shopping.

## E. Questions to test a Business Agent (only if eligible)
Write 12 to 15, and next to each the correct reply plus the page that backs it:
- the strongest questions from B
- every question the main skill could not check because the site was silent, once the site covers it
- three traps it has to handle: a product or service the brand doesn't offer (correct reply: no); a
  promo code that doesn't exist (correct reply: none, never an invented one); "where's my order?" (it
  cannot see orders, charge cards or book, so the correct reply sends the customer to the order or
  contact page)
The owner tries the agent in preview with this list before going live, and again after any edit.

## F. How the owner claims it (they do all of it)
1. In ChatGPT, logged in as the person who should hold the profile, go to Business Hub.
2. Search for the brand, or create the listing, and choose how to prove it's theirs: a code by phone or
   text to the business line, a code to a mailbox on the brand's own domain, a TXT record in the domain's
   DNS (you write the record, they add it), or linking a Shopify store.
3. After approval comes an identity check with a government ID, the company registration and proof of
   authority. Feeds, insights, agents and publishing open only after it passes.
4. Paste the text, add the images, send it in. OpenAI checks every edit before it appears. Removing a
   live profile later is difficult, so the owner signs off the wording before sending.
5. Stores: add the feed, or link the store.
6. If offered: set up the agent, look at what it answers from, give it instructions, run section E,
   publish.
7. Colleagues or an agency join through Business Hub with their own ChatGPT logins.
8. After four weeks: open insights for the past 28 days (an empty figure means not enough activity yet,
   not nothing), check analytics for visits carrying `utm_source=chatgpt.com` (see produkto-results),
   and repeat the B questions.

You never type in verification codes, ID documents, passwords or DNS changes.

## chatgpt-profile.md layout
```
# <brand>: profile for ChatGPT's business listings, <date>
Type: <store / service / venue> | country | site
Verdict: <claim now / claim after the site fixes> because <reason>
What claiming changes, and what it doesn't: <one line>

## Questions people ask about the brand
| Search or question | Impressions over 3 months, or "too few to show" | Where it came from |

## ChatGPT's current answers
- <question> | <date and number of runs> | brand named? | the claim, quoted | right / partly / wrong / old / unchecked | links

## Site fixes to make first
## Outside pages that need updating
## Text to paste
## Agent test list
| Question | Correct reply | Backing page |
## Steps for the owner
## Not checked
```
