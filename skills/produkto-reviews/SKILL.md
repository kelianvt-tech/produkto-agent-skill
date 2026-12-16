---
name: produkto-reviews
description: Builds an honest review presence on the review sites AI assistants check before they recommend a brand (Google, Trustpilot, G2 and Capterra for software, niche and marketplace review sites, and product reviews for brands that sell online). Maps which sites each AI app cites, lists the profile fixes, plans a fair way to ask every customer for a review, drafts replies, and pulls the buyers' own words out of reviews. Use when someone asks to get more reviews, why AI says customers complain about them, whether their Trustpilot or G2 profile matters, or for the review part of their AI visibility plan.
---

# Produkto reviews

Before an AI assistant recommends a brand, it often reads what customers say about it on review sites.
This skill finds which of those sites the AI apps actually use for the brand's category, gets the
brand's listings there complete and current, and sets up a steady, honest way to collect reviews from
real customers, within each site's rules and the law.

One rule, one moment, the same ask for everybody. Hand-picking who gets asked makes the rating worthless.

## When to use it, and when not

Use it for: review sites that show up in AI answers, listings that are missing, thin, stale or wrong,
AI repeating a complaint the brand already fixed, competitors with far more recent reviews, and learning
the words buyers use.

Not for:
- The buyer questions, the first AI check and the plan: **produkto-agent**.
- "Best X" and comparison articles: **produkto-lists**.
- Reddit, Quora and forum threads: **produkto-community**.
- Wrong facts that come from the brand's own site or a directory: **produkto-brand-facts**.
- Review markup on the brand's own product pages, and shopping feeds: **produkto-shopping**.

## What you need

Required:
- Brand, category, main country and language, and what kind of business it is (software, app, online
  shop, consumer device, service).
- The cited pages behind its questions. Reuse `produkto/<domain>/answers.jsonl` from produkto-agent if it
  exists. You add review questions either way (step 1).
- Who can log in to each listing (vendor portal, business account, seller or developer account).
- The point where a customer first gets the benefit (first successful use, a few days after delivery,
  job finished, renewal), and which channels may lawfully reach them.

Helpful:
- Recent reviews of the brand and two or three rivals, low ratings included.
- What support hears most, and why customers leave.
- Any incentives, review apps or "rate us" pop-ups already running, to test them against each site's rules.

With no access to anything: open each listing in a browser and copy the newest 50 reviews per site, for
the brand and two rivals, with date, stars and text. Give the owner a paste pack to run the review
questions in ChatGPT, Perplexity and Google AI Mode in a private window. Most sites let a business claim
its listing and answer reviews for free, and that covers everything this skill needs.

## Ground rules

1. **Files only.** You draft listing text, request messages and replies. You never post a reply, send a
   request, edit a listing or contact a customer. The owner does.
2. **Only genuine customers' reviews.** No made-up, paid-for, traded or ghost-written reviews, and no
   employees or relatives posing as buyers. The FTC's consumer review rule in the US forbids fake and
   bought reviews, hidden insider reviews and pressure to suppress reviews; the UK bans fakes and hidden
   paid-for reviews too. In other countries, check the local law.
3. **Never filter.** No route where satisfied customers get the review link and dissatisfied ones get a
   support form, and no "love us? leave a review". Google, Trustpilot, G2 and Capterra all forbid it.
4. **Incentives depend on the site.** Many forbid them outright; a few software review sites allow a
   small one, offered to all, declared, and never linked to the score. Read the current rules
   (`references/platform-rules.md`) before every campaign.
5. **Never invent facts, ratings, counts or quotes.** A missing fact is `[ask: ...]`. Keep private
   reviewers' names out of every file; report themes.
6. **Never promise results.** A complete listing and a steady stream of real reviews give AI accurate
   material to read. Nobody can say what it will do with it.
7. **Accuracy before volume.** When AI repeats a wrong listing fact, fix the listing. More reviews won't.
8. No em dashes. Plain words; explain a term the first time.

## Steps

Make the folder `produkto/<domain>/reviews/`.

1. **Map the review sites each AI app cites.**
   - Add review questions to the brand's set (unlike buyer questions, these name the brand): "is <brand>
     legit", "<brand> reviews", "is <brand> worth the money", "common problems with <brand>", "<brand> or
     <competitor>", "most dependable <category>". Search each the way a buyer would, record the cited
     pages in `answers.jsonl` (same format as produkto-agent), and add them to the owner's paste pack.
   - From all answers, list every cited page on a review or rating site. For each site and each app: how
     many runs cited it, on which questions, and whether the page was the brand's own listing, a rival's,
     or a ranking page for the whole category (those rankings are mostly built from reviews, so new
     reviews move them too).
   - Look for the usual sites for this kind of business (`references/platform-rules.md`), but only count
     what the answers show.
   - **Priority:** a site cited by two or more apps, or on three or more questions. A site no app cites
     here is "Skip for now" for this purpose, however well known.
2. **Check each priority listing.** Claimed or not, and by whom? Then: brand name spelled as on its own
   site, the right category (a wrong one lands the brand in the wrong comparisons), a description that
   matches the brand's own one-liner, prices with the date they were correct, current images and video,
   the website link, contact details. Write down the score, how many reviews in all, how many in the past
   three months, the date of the latest, the share that got an answer from the brand, and the three
   complaints that come up most. A wrong fact that AI also repeats: do first. No listing on a priority
   site: claim or create the free one before anybody is asked to review.
3. **Set the brand beside two or three rivals** on each priority site: score, total, past three months,
   answer rate. Chase recent reviews and the brand's real customer groups, not a rival's all-time total.
4. **Plan the requests** in `request-plan.md` (timing and wording in `references/templates.md`):
   - **Who:** all customers past the point of real benefit, chosen by a rule that never looks at
     satisfaction. Leave people out only for neutral reasons, such as employees, resellers or very new
     accounts, and write the reason down.
   - **Timing:** the same trigger for all, soon after they have had the benefit.
   - **Where:** one site per message, the one AI cites most; alternate groups if two sites matter. Use
     the site's own review link or invitation tool.
   - **Wording:** brief and even-handed. No mention of stars, no hints about what to write, nothing on
     offer that the site forbids.
   - **Consent:** only people the brand is allowed to contact.
   - Keep it a steady trickle, not a burst: sites flag sudden jumps, and buyers look at how recent reviews are.
5. **Draft answers to reviews,** worst first, in `replies.md` (patterns in `references/templates.md`).
   Thank the person, say in a few words what went wrong for them, give the fix or the current fact and
   when it changed, and name someone they can reach. Nothing private in public. Nothing may be offered in
   return for editing or deleting a review. Suspected fake, rival or off-topic reviews go through the
   site's reporting process with evidence, never a public accusation. Answers are public text AI may read,
   so write dated facts, not slogans.
6. **Learn the buyers' words** in `buyer-words.md`: from 100 to 300 recent reviews of the brand and its
   rivals, low ones included, tag what people bought it to do, who they are, what set them looking, what
   they used before, the results they describe, what went wrong and why they changed brands. Turn that into
   buyer questions in their own words (for **produkto-content-plan**), "who it's for" lines for pages (for
   **produkto-writer**), the comparison points buyers really weigh, and product feedback for the owner.
   Reuse a review on the brand's own site only with credit and as each site's terms allow.
7. **Compare what AI says with what reviewers say.** Run the review questions and test each claim ("buyers
   say delivery takes ages") against roughly a year of recent reviews.
   - A complaint that is out of date: answer those old reviews with the fix and its date, update the
     listing, note the change somewhere dated on the brand's site, and find where AI picked it up:
     **produkto-brand-facts**.
   - A complaint that is still true: that is work on the product or service, and you say so plainly. Fix
     the cause; better reviews come after.
8. **Plan the re-check** in `REVIEWS.md`: each month, per site, total, past three months, score and answer
   rate; per app, with two or three runs per question, which review sites get cited, whether the brand's
   listing is among them, how often the brand is named on review questions, and how it is described
   (quote it). Redo the site map at least every quarter. Only treat a change as real if it shows up in two
   monthly checks running.

**If the brand sells products online:**
- Product reviews matter as much as brand reviews: on the brand's own product pages (its review app),
  on Amazon, and on retailers that stock it. Map which of those AI cites, product by product.
- For each focus product, write down the review count and latest review date on the brand's page, on
  Amazon and on each retailer page AI cited. Reviews on a retailer but none on the brand's own page is a gap.
- Ask a fixed number of days after delivery, long enough to have used it, through the review app's
  after-purchase email or Amazon's own review request button. Amazon buyers are never asked for good
  reviews or to take bad ones down, and no incentives outside Amazon's own programme.
- Don't copy reviews from other sites into the brand's own rating markup (code that shows Google a page's
  score): Google says not to. The markup itself belongs to **produkto-shopping**.
- Retailer and marketplace listings (title, images, details) are listings too: check them in step 2.

## With DataForSEO (optional, paid)

The owner pays DataForSEO per call, so follow the cost rules in `../produkto-agent/references/dataforseo.md` first (say the cost, wait for a
yes, log every call). Use the helper `../produkto-agent/scripts/dfs.py`.
- **Read the reviews in bulk:** Trustpilot and Google reviews for the brand and two or three competitors,
  to find the complaints and praise AI is likely to repeat, before drafting replies and the review plan.
- **Which review sites AI cites:** live runs of the buyer questions in each app; count the review
  platforms among the cited pages.

## What you hand back

All in `produkto/<domain>/reviews/`:
- `REVIEWS.md`: a three-line summary (the situation, the biggest issue, the first move), how it was
  measured (questions, apps, runs, date, country), a table of cited review sites per app (site, which apps
  and how often, questions, brand's listing cited or not, brand's score, total and past three months, the
  leading rival), listing fixes in order, the rival comparison, what AI says about the reviews against
  what is true, sites to skip and why, the re-check plan, what you could not check, and **Next**.
- `request-plan.md`: who, when, where (site and link type), the exact wording per site, the rules read
  and the date read, legal notes.
- `replies.md`: reviews that need an answer (links), a draft for each, and reviews to report with why.
  Nothing posted.
- `buyer-words.md`: tagged themes, new buyer questions, lines for pages, recurring complaints.

Label each action **Do first**, **Do next**, **Worth doing** or **Skip**, and each claim with where it came
from: **seen**, **owner's data** or **guess**.

**Next:** **produkto-brand-facts** for each stale or wrong claim AI repeats, **produkto-content-plan** with
the new buyer questions, **produkto-results** to repeat the check next month.

## Stop and ask the owner if

- They want reviews written or bought, posted by staff, friends or an agency, asked only of happy
  customers, rewarded where the site forbids it, or a reviewer pushed to delete one.
- A site has flagged or suspended the brand's listing. Pause every request until you know why.
- The brand works in health, finance, law or another regulated field: an answer must never reveal that
  the reviewer was a patient or client, and the templates need sign-off.
- A review accuses the brand of something grave, like a safety problem, fraud or discrimination. It goes
  to the owner, not into a template.
- The site map rests on fewer than 10 questions or a single run each: present it as provisional.
- Finishing a step would mean contacting customers or posting anything.
