# Produkto agent: free Claude skills for AI visibility

Buyers now ask ChatGPT, Perplexity and Google what to buy and who to trust. These skills run, once, the
work the [Produkto](https://getprodukto.com) agent does for a brand every day: find out whether AI names
you or your competitors, and which pages it reads to decide, then draft the work that changes it.

They work for any company: an online store, a consumer product brand, a B2B or software company. Where an
online store needs something extra (catalog, product feeds, shopping results), the skills add it.

Everything is written to files for you to read and use. **Nothing is ever published, posted or sent.**

## Install

In [Claude Code](https://claude.com/claude-code):

```
/plugin marketplace add kelianvt-tech/produkto-agent-skill
/plugin install produkto-agent@produkto
```

Then ask: **run the Produkto agent for yourbrand.com**

From a terminal instead: `claude plugin marketplace add kelianvt-tech/produkto-agent-skill` then
`claude plugin install produkto-agent@produkto`.

## Start here: produkto-agent

Reads your site (and your catalog, if you sell online), writes the questions buyers ask AI about what you
sell, asks them, scores how often you're named and who is named instead, maps the sites AI reads, drafts
the first pitches, guides and fixes, and hands back a 90-day plan. Every line of the plan names the skill
below that does the full version.

## The other skills

Ask for them by name ("run produkto-lists for yourbrand.com"), or let the plan send you there.

**Get mentioned where AI looks**

| Skill | What it does |
|---|---|
| `produkto-lists` | Finds the "best X", comparison and review pages AI cites for your buyers' questions, scores and sorts them, drafts a pitch or correction for each, checks any paid placement before you pay, and reviews your links against competitors' |
| `produkto-reviews` | Finds the review sites AI checks for your category, fixes your profiles there, plans honest ways to get more reviews, drafts replies |
| `produkto-youtube` | Finds the questions where a video helps, the creators to pitch, and writes titles, descriptions, chapters and captions for your own videos |
| `produkto-community` | Finds Reddit, Quora and forum threads AI already cites where you can honestly help, scores which outside platforms are worth posting on, drafts LinkedIn articles and posts for your own accounts |
| `produkto-brand-facts` | Finds what AI gets wrong about you (price, what you sell, mixed up with another company), traces each claim to its source, writes your fact sheet and your ChatGPT business profile, reviews your trust signals |

**Pages on your site**

| Skill | What it does |
|---|---|
| `produkto-content-plan` | Decides what to write or fix next: page inventory, opportunities from Search Console, the sub-questions AI looks up, grouping searches into pages, your pages competing with each other, and one brief per page |
| `produkto-writer` | Writes from a brief: guides, comparison and alternatives pages, product, service and landing pages, passages AI can quote, then a 40-point check and a paste-ready file for your CMS |
| `produkto-page-review` | Improves pages you already have: before/after edits, landing page review, better titles for pages people see but don't click, internal links to add |
| `produkto-shopping` | For brands that sell online: products shown with the right price in ChatGPT shopping, Google and Perplexity, product feeds, markup, filter and variant pages, images. Also structured data and images for any site |

**The site and the results**

| Skill | What it does |
|---|---|
| `produkto-site-health` | Checks AI crawlers and Google can reach and read your site: robots rules per crawler, firewall blocks, llms.txt, indexing, canonicals, speed, sitemaps, and a before/after snapshot when the site changes |
| `produkto-international` | Checks or plans country and language versions: the setup, hreflang tags, the default version, and whether each market's AI answers and Google show the right one |
| `produkto-results` | Measures what AI actually sends you with free tools (Google Analytics, Search Console, Bing), explains what rose or dropped, and repeats the same questions to see what moved |

## What you get

A folder `produkto/<your-domain>/` with `PLAN.md` (the ranked plan), `score.md` (how often you're named,
who instead, the sites AI cites), `fixes/` (pitches, guides, page and crawler fixes), `paste-pack.md` (the
same questions to paste into ChatGPT, Perplexity, Google and Copilot), and one subfolder per skill you run.

## Good to know

- No paid tools needed. The skills use your public pages, and Google Search Console, Bing Webmaster Tools
  and Google Analytics if you have them. Answers come from Claude with web search; use the paste pack to
  check the other assistants yourself.
- **Faster with DataForSEO (optional).** With a [DataForSEO](https://dataforseo.com) account, the skills
  can ask your questions in ChatGPT, Gemini, Perplexity, Claude and Google's AI results automatically, find
  the pages AI cites most, and add real search numbers. You pay DataForSEO per call: the skills say the
  cost first, wait for your yes, and log every call. Set `DATAFORSEO_LOGIN` and `DATAFORSEO_PASSWORD` in
  your terminal.
- **Using Produkto already?** Connect Produkto's connector (`https://app.getprodukto.com/mcp`) and the
  skills read your tracked questions, daily answers, citations and Search Console data from it. They only
  read: nothing is published or scanned unless you ask.
- AI answers change between runs, people and days. Treat one answer as a hint, and compare repeat runs.
- Nobody can guarantee an AI will recommend a brand. The skills say what each step does and why.
- The scripts read public pages only, politely, under an honest name. Nothing is sent anywhere, except
  your own DataForSEO calls if you choose to use it.

## Doing this every week

[Produkto](https://getprodukto.com) runs this continuously: your buyer questions asked in ChatGPT,
Perplexity and Google every day, drafts published to your store when you approve them (with undo),
pitches sent from your Gmail, and every change re-checked after it goes live.

MIT licensed. Read every file before you install; it's all plain text and small Python scripts.
