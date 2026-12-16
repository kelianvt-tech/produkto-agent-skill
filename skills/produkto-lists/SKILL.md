---
name: produkto-lists
description: Gets a brand a fair, accurate place on the "best X", comparison and review pages AI assistants cite when buyers ask about its category. Finds and scores those pages, records where the brand stands on each, drafts inclusion pitches and correction requests, keeps an outreach log, checks any paid placement before money changes hands, and reviews the brand's own links plus the link gap against competitors. Use when someone asks to get on best-of lists, why AI recommends competitors and not them, whether a sponsored post or guest post is safe to buy, to check their backlinks, whether to disavow, or why competitors have more links.
---

# Produkto lists

AI assistants answer "best X for Y" mostly from pages other people wrote: roundups, comparisons, reviews.
This skill finds the ones they actually use for the brand's buyer questions, separates the pages an
outsider can affect from the ones nobody can, and prepares the honest ask for each. It also covers two things that come up on the
way: whether a paid spot is safe, and the brand's own links.

An editor owes the brand accurate facts, not a place. Ask for accuracy first; earn the place.

## When to use it, and when not

Use it for: getting onto cited lists, fixing wrong facts on them, vetting a sponsored post, guest post,
link insertion, syndication deal or press release, reviewing backlinks, a manual action for unnatural
links, and the link gap against competitors.

Not for:
- The buyer questions, the first AI check and the 90-day plan: **produkto-agent**.
- Review sites (Trustpilot, Google, G2, Amazon): **produkto-reviews**.
- Reddit, Quora and forum threads: **produkto-community**.
- Creator videos: **produkto-youtube**.
- Wrong facts that come from the brand's own site, Wikipedia or a data directory: **produkto-brand-facts**.
- Comparison pages on the brand's own site (best-of, head-to-head, alternatives): **produkto-writer**.
- Links between the brand's own pages: **produkto-page-review**.

## What you need

Required:
- The brand's domain and one-line description, its category, and who it is genuinely best for.
- The cited pages behind its buyer questions. Reuse `produkto/<domain>/answers.jsonl` and
  `questions.md` from produkto-agent if they exist. If not, do a short version yourself (step 1) and say so.
- Who will send the pitches and answer replies: a real named person, not "the team".

Helpful:
- Current prices and plans (with the date checked), proof the brand can share (ratings with counts,
  customer stories with permission, its own data with method), screenshots, logo files, a press page.
- Deals that already exist with publishers: commission programmes, paid listings, partnerships.
- Past outreach, so nobody is pitched twice by accident.
- For the link review: Google Search Console and Bing Webmaster Tools access, or their exports, and the
  brand's link-building history (agencies, guest posts, bought links, swaps).

With no access to anything: everything works from public pages. Search in a private window, open each
cited page, and write down position, wording, author and contacts by hand. Give the owner a paste pack so
they can run the questions in ChatGPT, Perplexity and Google AI Mode in a private window and paste the
answers back.

## Ground rules

1. **Files only.** You write drafts. You never send an email, fill in a form, pay, sign or publish. The
   owner does that, message by message.
2. **Never invent facts about the brand.** Every fact in a pitch comes from the brand's own pages or the
   owner. A missing fact is written `[ask: ...]`.
3. **Never promise results.** Say what each ask does and why. AI answers change from run to run and a
   list change takes time to show up, if it shows up at all.
4. **Work the pages AI already cites.** A list nobody cites is a plain link project, not this one. Rank
   by how often and how widely a page is cited, never by a third-party authority score.
5. **Ask for the slot the brand honestly fits** ("best for small teams", "best under £50"), never first place.
6. **Paid inclusion only when disclosed.** The page must say it is paid next to the listing, and the link
   must carry `rel="sponsored"` or `rel="nofollow"` (tags that tell Google a link was paid or not vouched
   for). Paid links without them break Google's spam policies, and so does trying to manipulate AI answers.
7. **Pitch rules** (full version in `references/pitches.md`): one pitch per page, written for that page,
   about 120 words at most, no links, no mention of AI or search, no criticism of other brands, one
   follow-up after about a week, then stop. Never guess an email address.
8. No em dashes in anything you write. Plain words; explain a technical term the first time.

## Part A: the cited lists

Make the folder `produkto/<domain>/lists/`.

1. **Collect the candidate pages.** From `answers.jsonl`, take every cited page on the buyer questions
   that compare or recommend: "best X", "best X for <need>", "alternatives to <competitor>", "<A> vs <B>",
   "is X worth it". Keep lists, comparisons, roundups and review articles.
   - Clean each address: drop tracking bits (`utm_...`, `#:~:text=` fragments), follow redirects, merge
     copies of the same page.
   - Keep each AI app as its own source. Google AI Overviews and AI Mode count as two.
   - Add a second set: Google's top 10 in a private window for the 3 to 5 main "best <category>" searches.
   - No `answers.jsonl`? Write 10 to 15 such questions (never naming the brand), search each as a buyer
     would, record the cited pages, and write `paste-pack.md` for the owner. Mark the targets provisional.
2. **Score each page with two plain counts:** how many answers cited it, and for how many different
   questions and apps. Sort by questions, then answers.
   - **Group A:** cited for 3 or more questions, or by 2 or more apps.
   - **Group B:** cited for 2 questions, or several times by one app.
   - **Group C:** cited once only. Keep an eye on it, no pitch for now.
3. **Note the brand's place** on every A and B page. Fields in `references/pitches.md`: listed or
   not, position as "3 of 12", any segment label, whether name, category, price and key facts are right
   today (quote wrong lines exactly), which competitors are listed and where, who holds the slot the brand
   would honestly fit, last updated date, author, stated criteria, disclosure, and how links are marked
   (sponsored, nofollow, `/go/` or `ref=` affiliate redirects).
4. **Give each page one class:**
   - **Editorial:** named author, stated criteria, real updates, not owned by a vendor. Pitch or correct.
   - **Affiliate:** earns mainly from commission links. Often pitchable, but inclusion may need an
     affiliate programme. Joining one is the owner's business call (step 8).
   - **A competitor's own list:** skip. Write only if it gets a fact about the brand wrong, and pass
     anything that might be libellous to the owner instead of answering it.
   - **Community or review site:** Reddit, forums, Q&A, review-site category pages, launch sites. Not
     pitchable; hand to **produkto-community** or **produkto-reviews**. Video reviews: **produkto-youtube**.
   - **Reference:** Wikipedia, public bodies, educational pages, homepages, documentation. No outreach;
     wrong facts go to **produkto-brand-facts**.
5. **Choose the ask** for each pitchable page:
   - Not listed, a real fit: inclusion pitch for one named segment. Group A first.
   - Listed with wrong facts: correction request. Do it first when AI repeats the wrong fact.
   - Listed, correct, low down: send only real news (a new plan, new proof) and let the author decide.
   - Cited, but last touched more than 12 months back: offer fresh facts the author can drop in.
   - Not a fit (a roundup of free tools when the brand has no free tier, or a list for another kind of
     buyer): skip, and write down why.
   - Pay-to-list or "featured spot" offer: stop and run Part B first.
6. **Build the pitch kit once** in `pitch-kit.md` (template in `references/pitches.md`): fact sheet
   dated "facts as of <date>", the segment the brand is best for with checkable evidence, who should pick
   something else, proof, the free account or sample offer, and 3 to 6 current captioned screenshots.
7. **Draft pitches and corrections** in `pitches.md`, one per page, to the contact you found and where you
   found it. See how often the page gets refreshed (an "updated on" note, or older copies in the Internet
   Archive) and suggest sending a few weeks before the next refresh. Test each draft: if it would still
   make sense sent to a different page, it isn't specific enough. Someone who said no: leave them alone
   for half a year, unless something big has changed.
8. **Paid or affiliate deals the owner chooses:** visible disclosure next to the listing, links marked
   sponsored or nofollow, the publisher alone decides the ranking and wording, no fee tied to a position.
   Keep a note of the amount, the publisher, the page, and the disclosure text exactly as it appears.
9. **The brand's own "best X" pages:** only honest ones, each answering a question buyers really ask,
   with the category leader on it, a real drawback for the brand, and the brand placed where it fits. Hand to **produkto-writer**.
   No templates that put the brand first across dozens of near-identical pages.
10. **Outreach log and monthly re-check** (`outreach-log.md`, fields in `references/pitches.md`). Each
    month re-read every A and B page and re-ask the same questions on the same apps, 2 to 3 runs each.
    A list earns the credit only if it was edited before the brand's mention rate went up, and the rise
    held for two monthly checks running. Otherwise write "no measurable change yet".

**If the brand sells products online:** lists are often about a product type ("best trail running
shoes"), so record which of the brand's products fits each list and pitch that product. Check the
product name, price and availability on the list against the live product page; a discontinued or
renamed product is a correction. Offer a free sample instead of an account, only if the owner agrees,
and say the author may disclose it.

## Part B: before paying for any placement

Run this whenever the owner is offered, or wants to buy, a sponsored article, guest post, link insertion,
paid list spot, syndication deal, press release or contributor account. Full checklist and verdict
template in `references/paid-placements.md`. One file per offer: `paid-check-<host>.md`.

1. **Name the deal:** what is bought, who writes it, who publishes it, what changes hands. Money, free
   product, a discount or a link swap all count as payment.
2. **Check the host really runs that section:** read 5 to 10 posts in it. Real named authors, real
   editing, part of the site's own navigation and topics, original text (search a sentence in quotes),
   quality the host's own editors would publish. Two fails or more: no.
3. **Look for red flags:** topics the host never covers, many sponsored posts a week, a marketplace price
   list, offer words like "dofollow", "no sponsored tag", "permanent link", "guaranteed indexing", "gets
   you into ChatGPT". Any of those last ones alone is a no.
4. **Set the terms:** every paid or gifted link marked sponsored or nofollow, brand or plain address as
   link text, one or two links, disclosure above the headline, content unique to that host, the host keeps
   editorial control.
5. **Value it by its readers,** not its scores. If AI already cites this host's editorial pages, earning
   coverage there (Part A) beats renting a corner of it.
6. **Verdict:** Go, Go with changes, or No, with the reasons and the terms to put in writing.

Link insertions into old articles and rented sections start at No.

## Part C: the brand's own links and the gap

Run it when asked about backlinks (links from other sites to the brand), a manual action, sudden drops,
or why competitors have more links. Full method in `references/links.md`. Output: `links.md`.

1. **Gather free data:** Search Console's Links report export, Bing Webmaster Tools' backlinks export.
   A free public backlink checker can add a sample; faster if you already pay for a link tool. Note each
   source's limits: none sees every link.
2. **Check Search Console's Manual actions report first.** An unnatural links action changes the whole job.
3. **Describe the profile:** referring sites (count sites, not links), how many of the top 30 to 50 are
   on topic and real, link types, which pages earn links, the link text mix.
4. **Explain spikes and losses,** and list links pointing at pages that now return an error. Each gets a
   redirect to the closest live page, never all to the homepage. Redirects are the owner's change to make.
5. **Make the risk call:** ignore, monitor, or remove. A disavow file (a list telling Google to ignore
   some links) only with a manual action or a clear link scheme the brand itself built. Never because a
   tool labelled links "toxic".
6. **Run the gap** against 3 to 5 competitors that show up in the answers: sites that link to two or more
   of them and not to the brand, why each links, and the competitors' most linked pages.
7. **List realistic openings only:** pages that name the brand without a link, partner, supplier and
   stockist pages, curated resource pages, original data worth citing, and dead links the brand's page
   could replace. Draft the asks with the pitch rules. Never buy links, swap at scale or use networks.

## With DataForSEO (optional, paid)

The owner pays DataForSEO per call, so follow the cost rules in `../produkto-agent/references/dataforseo.md` first (say the cost, wait for a
yes, log every call). Use the helper `../produkto-agent/scripts/dfs.py`.
- **Find the targets faster:** the pages and sites AI cites most for each category phrase, from DataForSEO's
  mentions database (top mentioned pages and domains, per platform). Use them as candidates for step 1,
  then confirm each with a live run before you pitch.
- **Live runs per app:** ask the money questions in ChatGPT, Gemini, Perplexity, Claude, AI Overviews and
  AI Mode, 2 to 3 runs each, instead of the paste pack; add every cited page to `answers.jsonl`.
- **The Google tier:** the top 10 for each main "best <category>" search, by country.

## What you hand back

All in `produkto/<domain>/lists/`:
- `LISTS.md`: a three-line summary (the situation, the biggest issue, the first move), how it was measured
  (questions, apps, runs, date), the targets table (group, page, class, cited counts, brand's position,
  ask, priority), corrections, skipped pages and why, paid offers to decide, what you could not check, Next.
- `pitch-kit.md`: fact sheet, best-for segment and who it isn't for, proof, offer, screenshots.
- `pitches.md`: one draft per page with contact, where it was found, subject, text, follow-up. Not sent.
- `outreach-log.md`: one row per page, and the date of the next monthly check.
- `paid-check-<host>.md`: only when Part B ran.
- `links.md`: only when Part C ran: data used, manual actions, profile, risk verdict, redirect list, gap,
  openings with draft asks.

Label each action **Do first**, **Do next**, **Worth doing** or **Skip**, and each claim with where it
came from: **seen** (you read it), **owner's data**, or **guess**.

End `LISTS.md` with **Next**: **produkto-reviews** for review-site targets, **produkto-writer** for an
honest comparison page the brand lacks, **produkto-results** to repeat the check next month.

## Stop and ask the owner if

- They want to pay for an undisclosed place, buy first position, leave paid links unmarked, or offer an
  author money for a better verdict.
- The plan means mass or automated outreach, fake personas, scraped or guessed addresses.
- A page says something about the brand that might be libellous, or concerns safety or legal matters.
- The category is regulated (health, finance, legal, alcohol, gambling) and pitch claims need review.
- There is a manual action, or signs of bought links and the owner hasn't told you the history.
- The targets rest on one run or fewer than 10 questions: present them as provisional and ask whether to
  run more first.
