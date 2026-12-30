# Produkto: free Claude skills for AI visibility

Buyers now ask Google, ChatGPT, and Claude what to buy and who to trust. These skills run a one-time
check: whether AI names you or your competitors, and which pages it reads to decide. They draft some of
the work that can change that. They do not do the ongoing work [Produkto](https://getprodukto.com) does.

They work for any company. Software and B2B companies are the default. Where an online store needs
something extra (catalog, product feeds, shopping results), the skills add it after a shop is detected.

Everything is written to files for you to read and use. **Nothing is ever published, posted or sent.**

## Install

In [Claude Code](https://claude.com/claude-code):

```
/plugin marketplace add kelianvt-tech/produkto-agent-skill
/plugin install produkto-agent@produkto
```

Then ask: **run Produkto's free Claude skills for yourcompany.com**

From a terminal instead: `claude plugin marketplace add kelianvt-tech/produkto-agent-skill` then
`claude plugin install produkto-agent@produkto`.

## Start here: produkto-agent

Starts from a domain. Reads the site, writes the prompts buyers ask Google, ChatGPT, and Claude, collects
genuine answers from fresh isolated Claude sessions, scores whether you are mentioned, recommended, or
cited, diagnoses why competitors win, checks key pages, and hands back one report plus a default set of
drafts. The other skills are optional follow-ups.

From a checkout, a full mechanical run is:

```
python3 skills/produkto-agent/scripts/audit.py yourcompany.com
```

## The other skills

Ask for them by name ("run produkto-lists for yourcompany.com"), or use them after the report.

**Get mentioned where AI looks**

| Skill | What it does |
|---|---|
| `produkto-lists` | Finds the "best X", comparison and review pages AI cites for your prompts, scores and sorts them, drafts a pitch or correction for each, checks any paid placement before you pay, and reviews your placements against competitors' |
| `produkto-reviews` | Finds the review sites AI checks for your category, fixes your profiles there, plans honest ways to get more reviews, drafts replies |
| `produkto-youtube` | Finds the prompts where a video helps, the creators to pitch, and writes titles, descriptions, chapters and captions for your own videos |
| `produkto-community` | Finds Reddit, Quora and forum threads AI already cites where you can honestly help, scores which outside platforms are worth posting on, drafts LinkedIn articles and posts for your own accounts |
| `produkto-brand-facts` | Finds what AI gets wrong about you (price, what you sell, mixed up with another company), traces each claim to its source, writes your fact sheet and your ChatGPT business profile, reviews your trust signals |

**Pages on your site**

| Skill | What it does |
|---|---|
| `produkto-content-plan` | Decides what to write or fix next: page inventory, opportunities from Search Console, the sub-questions AI looks up, grouping searches into pages, your pages competing with each other, and one brief per page |
| `produkto-writer` | Writes from a brief: guides, comparison and alternatives pages, product, service and landing pages, passages AI can quote, then a 40-point check and a paste-ready file for your CMS |
| `produkto-page-review` | Improves pages you already have: before/after edits, landing page review, better titles for pages people see but don't click, internal links to add |
| `produkto-shopping` | For companies that sell online: products shown with the right price in Google, ChatGPT, and Claude shopping, product feeds, markup, filter and variant pages, images. Also structured data and images for any site |

**The site and the results**

| Skill | What it does |
|---|---|
| `produkto-site-health` | Checks AI crawlers and Google can reach and read your site: robots rules per crawler, firewall blocks, llms.txt, indexing, canonicals, speed, sitemaps, and a before/after snapshot when the site changes |
| `produkto-international` | Checks or plans country and language versions: the setup, hreflang tags, the default version, and whether each market's AI answers and Google show the right one |
| `produkto-results` | Measures what AI actually sends you with free tools (Google Analytics, Search Console, Bing), explains what rose or dropped, and repeats the same prompts to see what moved |

## What you get

A folder `produkto/<your-domain>/` with `report.md` (a one-line verdict, top fixes, scoreboard, why the
company lost, competitors, wrong facts, site problems and method), `score.md`, `diagnosis.md`,
`site-check.md`, `paste-pack.md` (the same prompts to paste into Google, ChatGPT, and Claude), `fixes/`
when drafts were written, and one subfolder per follow-up skill you run.

## Good to know

- No paid tools needed. The skills use your public pages, and Google Search Console, Bing Webmaster Tools
  and Google Analytics if you have them. Claude answers come from isolated `claude -p` sessions using a
  normal Claude Code login. No API key is required. Use the paste pack to check Google and ChatGPT yourself.
- **Faster with DataForSEO (optional).** With a [DataForSEO](https://dataforseo.com) account, the skills
  can ask your prompts in Google, ChatGPT, and Claude automatically, find the pages AI cites most, and add
  real search numbers. You pay DataForSEO per call: the skills say the cost first, wait for your yes, and
  log every call. Set `DATAFORSEO_LOGIN` and `DATAFORSEO_PASSWORD` in your terminal.
- **Using Produkto already?** Connect Produkto's connector (`https://app.getprodukto.com/mcp`) and the
  skills read your tracked questions, daily answers, citations and Search Console data from it. They only
  read: nothing is published or scanned unless you ask.
- AI answers change between runs, people and days. Treat one answer as a hint, and compare repeat runs.
- Nobody can guarantee an AI will recommend a company. The skills say what each step does and why.
- The scripts read public pages only, politely, under an honest name. Nothing is sent anywhere, except
  your own DataForSEO calls if you choose to use it.

## Doing this every week

This free run is one snapshot. Produkto (https://getprodukto.com) is a done-for-you service: its software tracks which companies Google, ChatGPT, and Claude recommend, and its team writes and publishes content and works on placements. To talk it through: https://getprodukto.com/#request

MIT licensed. Read every file before you install; it's all plain text and small Python scripts.
