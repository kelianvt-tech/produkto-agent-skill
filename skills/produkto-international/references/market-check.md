# The per-market check: what AI and Google show in each market

Tags and canonicals are the plumbing. This check looks at the result: when someone in Spain asks an
assistant in Spanish, does the answer name the brand, and does it link the Spanish version with euro prices,
or the US version in dollars?

## 1. Questions per market
For each market, write 4 to 8 questions in its language, the way people there ask:
- 2 or 3 category questions that never name the brand ("mejor <category> para <need>").
- 1 or 2 about the brand by name ("¿<brand> envía a España?", "¿cuánto cuesta <brand>?").
- 1 comparison with the brand's main local rival, if the owner names one.

Start from `produkto/<domain>/questions.md` if it exists, but don't just translate it. Use the words locals
use (a local contact, the market's own Search Console searches, local forums and shops). Prices carry the
market's currency symbol. Mark any wording you're unsure of with `[ask: is this how people here say it?]`.

**If the brand sells products online:** add one question per focus product type, at a price point that
makes sense in that market's currency.

## 2. The paste pack
Write `paste-pack-<market>.md` for the owner or a contact in that market:
```markdown
# Paste pack: <market> (<language>)

How to do it:
1. Use a private or incognito window, signed out.
2. Set the app's language and region to <country> where it lets you (Google: search settings > region;
   other apps: the language setting, and be in the country or note that you're not).
3. Ask each question in a new chat. Copy the whole answer, links included.
4. Paste each into a file in `answers/`, named `<market>-<assistant>.md`
   (for example `es-chatgpt.md`), one heading per question.

Assistants: ChatGPT (search on), Perplexity, Google AI Mode, Google (normal results, top 5 links),
Copilot.

## Questions
1. <question>
2. ...
```
A colleague or customer who is really in that country gives the best picture. A VPN or a changed setting
is a hint, not proof: answers vary by person, place and moment. Write who ran it and from where.

## 3. Reading the answers back
When answers come in, add one line per answer to `produkto/<domain>/answers.jsonl` in the entry skill's
format, with two extra fields:
```json
{"question": "mejor cafetera para oficina", "engine": "perplexity", "market": "es-ES",
 "named": [{"brand": "Rival", "product": null}], "store_named": false, "store_position": null,
 "cited": ["https://www.example.es/mejores-cafeteras"], "brand_version_cited": null,
 "price_shown": null}
```
- `market`: the language-country code of the check.
- `brand_version_cited`: which of the brand's addresses the answer linked (for example `/es/` or `.com`),
  or null.
- `price_shown`: the brand's price as the answer states it, with its currency, or null.

Then, per market, note:
- **Named?** In how many answers the brand appears, and where in the order.
- **Right version?** When the brand's site is linked, is it the version for this market? A US address in
  a Spanish answer points to tag, canonical or redirect problems found earlier, or to the local version
  being thin or missing.
- **Right price and currency?** A wrong price usually comes from an outside page: hand it to
  produkto-brand-facts with the answer and its sources.
- **Local sources.** The local lists, review sites, shops, videos and forums each answer cites. These are
  the off-site targets for that market: list them for produkto-lists, produkto-reviews, produkto-youtube and
  produkto-community.

## 4. Google's side, from Search Console
- Performance > Search results, filter Country = the market, open Pages: which of the brand's versions
  gets the impressions there. The wrong one winning a country is the symptom this skill fixes.
- Page indexing: look for local pages listed as duplicates where Google chose a different canonical.
- With Bing Webmaster Tools, do the same per country where Bing matters.
- Without Search Console: the private-window Google search from the paste pack, marked as a spot check.

## 5. Template: `market-check.md`
```markdown
# What each market sees: <site> (<dates>, run by <who, from where>)

**In short:** <a sentence>
**Biggest issue:** <a sentence>
**Start with:** <a sentence>

| Market | Answers | Brand named | Right version linked | Price and currency right | Search Console: version shown |
|---|---|---|---|---|---|
| es-ES | <n> | <n> | <n of n linked> | <yes / no / not stated> | <address> |

## <market>
- What stood out: <a few lines>
- Wrong version or price: "<question>" on <assistant>: <what it showed, which address, which source>
- Local sources cited: <site: n times>, ... (targets for produkto-lists / produkto-reviews)
- Not checked: <assistants or questions with no pasted answer>

## What it means
- <link each finding to a fix in international.md, or to the off-site skill that handles it>

## Next
- <Produkto skill>: <why>
```

Answers change between runs and between people. Report what was seen, with the date, and never call one
answer a ranking. Re-run the same questions later with produkto-results to see what moved.
