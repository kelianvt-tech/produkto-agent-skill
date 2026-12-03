# Produkto agent: a free Claude skill for AI shopping visibility

Shoppers now ask ChatGPT, Perplexity and Google what to buy. This skill runs, once, the work the
[Produkto](https://getprodukto.com) agent does for an online store every day:

- **Finds the questions shoppers ask AI** about your products ("best X for Y", "X under $Z", "X vs Y").
- **Checks which of your products AI recommends**, and who it names instead.
- **Rewrites your product pages** so AI can match them to those questions, using only facts your pages
  already state, with questions for you where a fact is missing.
- **Drafts buying guides** for the questions you can win, in your store's voice.
- **Finds the "best of" lists and guides AI reads** that name your competitors and not you, finds who to
  contact, and drafts a short pitch for each.
- **Checks what blocks AI crawlers** (robots.txt, noindex, sitemap, llms.txt) and writes the fixes.
- **Hands back one ranked plan.**

Everything is written to files for you to read and use. It never publishes or sends anything.

## Install

In [Claude Code](https://claude.com/claude-code):

```
/plugin marketplace add kelianvt-tech/produkto-agent-skill
/plugin install produkto-agent@produkto
```

Then ask: **run the Produkto agent for yourstore.com**

From a terminal instead: `claude plugin marketplace add kelianvt-tech/produkto-agent-skill` then
`claude plugin install produkto-agent@produkto`.

## What you get

A folder `produkto/<your-domain>/` with:

| File | What's in it |
|---|---|
| `PLAN.md` | One ranked to-do, with the evidence and the draft for each step |
| `score.md` | How often you're named, your position, who's named instead, the sites AI cites |
| `fixes/product-*.md` | Rewritten titles, descriptions and spec tables, ready to paste into Shopify |
| `fixes/article-*.md` | Buying guide drafts |
| `fixes/offsite.md` | The pages to get on, who to contact, and a pitch for each |
| `fixes/technical.md` | Crawler, indexing and product data fixes, and an llms.txt draft |
| `paste-pack.md` | The same questions to paste into ChatGPT, Perplexity and Google AI Mode |

## Good to know

- It works product by product: shoppers ask for products, not brands.
- Answers come from Claude with web search, once, at one moment. ChatGPT, Perplexity and Google can answer
  differently, and the same question can get a different answer tomorrow. Use the paste pack to check the
  others, and treat single questions as a hint.
- It reads your public catalog (Shopify's `/products.json`) and public pages. Nothing is sent anywhere.
- Nobody can guarantee an AI will recommend a product. The skill says what each fix does and why.

## Doing this every week

[Produkto](https://getprodukto.com) runs this continuously: your buyer questions asked in ChatGPT,
Perplexity and Google AI every day, fixes published to Shopify when you approve them (with undo), pitches
sent from your Gmail, and every change re-checked after it goes live.

MIT licensed. Read every file before you install; it's all plain text and small Python scripts.
