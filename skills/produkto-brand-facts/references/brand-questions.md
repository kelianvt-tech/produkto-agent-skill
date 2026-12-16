# Brand questions and the paste pack

These questions name the brand on purpose: they test what AI says when someone already knows it. Write
them in the brand's language and for its main country. 20-30 in total, each tagged with the fact sheet
lines it checks (`[price]`, `[identity]`, `[policy: returns]`).

## Groups

**Who and what** (4-5)
- what is <brand>
- who is behind <brand> / who owns <brand>
- where is <brand> from
- is <brand> the same company as <similar name> (only if a namesake exists)

**Price** (4-6, asked three times each)
- what does <brand> cost
- is there a free trial, a free plan or free shipping at <brand>
- <brand> price for <a realistic order or team size>
- is <brand> worth the money

**Does it do this** (4-6)
- does <brand> <do a thing it really does>
- does <brand> work with <tool or platform>
- 2-3 questions about things the brand does NOT do or offer, to catch a false yes

**Trust** (4-5, asked three times each)
- is <brand> legit
- <brand> reviews
- <brand> complaints
- what is <brand>'s refund / return / cancellation policy

**Comparison** (3-5, asked three times each)
- <brand> vs <competitor>
- for <a real use>, which is better: <brand> or <competitor>
- alternatives to <brand> / cheaper alternatives to <brand>

**Old facts** (2-3)
- the former name, a product that was stopped, the old price

**If the brand sells products online:** add "does <brand> ship to <country>", "how long does <brand>
delivery take", "<brand> discount code" (it must not invent one), and one question about the hero
product by name ("is the <product> waterproof").

**If customers visit a location:** "<brand> opening hours", "<category> near <city>".

## paste-pack.md

```
# Brand questions for <brand>, <date>

How to run them (keeps answers comparable from month to month):
- Open a private window. In ChatGPT use a Temporary Chat with search on; in the others, log out or turn
  memory off. Stay in <country>.
- Apps: ChatGPT, Perplexity, Gemini, Google (note the AI Overview, and AI Mode separately), Copilot.
- Ask each question as written. Questions marked x3: ask three separate times (new chat each time).
- Paste each answer and the links it shows into answers/<app>-<date>.md, like this:

  ## Q3 how much does <brand> cost (run 2)
  <the full answer>
  Links: <every link shown>

1. what is <brand>  [identity]
2. what does <brand> cost  [price] x3
...
```

Your own web-search run goes in `answers/claude-web-<date>.md` in the same format, with a first line
saying it is a web search, not an AI app's answer.

## Clean-run notes
- Write down for each run: the date, the app, the model name when the app shows one, and whether it
  looked things up online.
- Saved memories and past chats can change how an assistant searches, so a logged-in run with memory on
  is not a clean run.
- Fewer than 15 questions, or one run each, is a first look, not a measurement.
