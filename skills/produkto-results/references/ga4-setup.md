# GA4: counting what AI assistants send

Other analytics tools (Plausible, Matomo, Fathom) work the same way: filter visits by referring domain.

## 1. Google's own AI channel
From mid-May 2026 GA4 labels sessions referred by AI assistants it recognises (it names ChatGPT, Gemini,
Copilot and others, without publishing the full list) and groups them as an AI assistant channel in the
default grouping, in a channel of their own. Check Google's help page on default channel groups for the current name.
- Reports > Acquisition > Traffic acquisition, by Session default channel group: is the AI channel
  there?
- Change the dimension to Session source / medium, then look for each of these: chatgpt, openai, perplexity, gemini,
  copilot, claude, deepseek, grok, meta.ai, mistral.
- Any of those still filed under Referral, Organic Social or Unassigned is a gap. Note the sessions;
  the custom group below catches them.
- Visits before mid-May 2026 stay where GA4 filed them at the time. The default rules can't be edited.
- AI Overviews and AI Mode are not here: Google counts them as Organic Search.

## 2. A custom channel group as a fallback (draft it; the owner or an Editor creates it)
Gives one definition across the whole history, because custom groups also apply to past data. Admin >
Data display > Channel groups > create a new group, copying the default group as the starting point.
- New channel, named so nobody confuses it with Google's: "AI referrals (custom)".
- Rule: Session source matches regex
  `chatgpt\.com|openai|perplexity|claude\.ai|copilot|gemini\.google|deepseek|meta\.ai|grok\.com|mistral`
- Order it above Referral, Organic Social and Unassigned, or those channels claim the visits first.
- A standard property allows two custom groups.
- Never use a bare `ai` in the pattern: it matches "mail", "email" and many other sources.
- To test: in Explore, a free-form table with Session source as rows and the new channel as the filter. Read every source it
  catches, remove wrong ones, add new assistants when they appear. Log each edit in `changes.md`.

## 3. Keep ChatGPT's tag
When ChatGPT links to a site, the link carries `utm_source=chatgpt.com`. That tag is what lets GA4 credit
visits from the app even when no referrer comes through.
- Open a few addresses that redirect (an old slug, `http://`, the other www variant) with
  `?utm_source=chatgpt.com` on the end. The final address must still carry it. If a redirect or plugin
  drops it before analytics loads, that is `Do next` for the developer.
- Never put UTM tags on the brand's own internal links: GA4 then credits later outcomes to the brand's
  own tag.
- Check the landing page report for other AI products' `utm_source` values and add them to the regex.

## 4. One saved report
A free-form exploration:

| Setting | Choose |
|---|---|
| Filter | the custom AI channel |
| Rows | Landing page + query string first, Session source second |
| Columns | Month |
| Values | Engaged sessions, Sessions, Session key event rate, every key event on its own, revenue |

Add a second view by First user source, for people who arrived from AI first and converted on a later
visit. Show both, labelled. The advertising attribution paths can show AI as an earlier step: context,
not proof.
- Compare each landing page's key event rate from AI with its rate from Organic Search. Measure it;
  don't assume AI visitors are better.
- Many AI sessions with almost no engagement usually mean bots, prefetching or a regex mistake. Leave
  them out and say so.

## 5. "How did you hear about us?" (draft; the owner adds it)
Options, AI ones in the middle of the list, never first: Google search; a friend or colleague; social
media; ChatGPT; Google's AI answer (AI Overview or AI Mode); Perplexity; Gemini; Copilot; Claude; another
AI assistant; podcast or newsletter; something else (with a text box). Optional is fine. Store the answer
with the customer or lead, and report counts each month next to GA4. People misremember, so show it as a
range, not a correction.

## setup.md layout
```
# Measurement setup: <site>, <date>
Tracked today: <tools, outcomes, consent notes>
## Gaps
1. <Do now / Do next / When there's time> <gap> | why it matters | drafted fix below
## Drafts for the owner
- Custom channel group: <rule, order, test result>
- Form question: <wording, options, where it goes>
- Redirect or tag fix: <addresses tested, what was lost>
## Not checked
```
