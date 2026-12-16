# Checking a paid placement before anyone pays

The point: buy an audience, never a ranking. Borrowing another site's standing is exactly what Google's
site reputation abuse rules go after, and when a section gets caught, the money doesn't come back.

## 1. Name the deal
| Type | Who writes | Who publishes |
|---|---|---|
| Sponsored article or advertorial | host or brand | host, paid |
| Guest post | brand | host, paid or not |
| Link insertion | n/a | a link slipped into an existing post |
| Syndication | brand | the same article republished elsewhere |
| Press release | brand | a wire service |
| Contributor account | brand | brand, directly on the host's platform |
| Section rental | a third party | a part of the host's site run by someone else |

Payment includes more than cash: gifted goods or accounts, discounts, swapped links or swapped posts all
count. Treat link insertions and rented sections as No unless the checks below prove otherwise.

## 2. Does the host really run the section?
Open somewhere between five and ten posts from that same section, not the host's best journalism. Give
each check a result (pass, not sure, fail) and note which post you looked at.
- **Author:** a named person with a bio. "Staff", "Admin", "Guest author" or nobody at all: fail.
- **Editing:** an editorial policy, a named editor, a way to request corrections, the host's own style.
  Text that sounds like the advertiser's sales page: fail.
- **Part of the site:** in its menus and categories, same design, links to and from its own articles,
  on its usual topics. A separate corner with its own look and nothing linking in: fail.
- **Original:** put one sentence from three of the posts in quotes into Google. Found elsewhere: fail.
- **Quality:** could the post sit next to the host's own reporting without looking out of place?

Two fails or more: No.

## 3. Red flags
- Subjects the host never otherwise covers (coupons, casinos, loans, crypto on a news, health or school site).
- Paid posts on off-topic subjects going up every few days. Count the last 30 days in the archive.
- The offer came from a marketplace spreadsheet of hundreds of sites priced by scores.
- Phrases in the offer such as "permanent dofollow link", "no ad label", "indexing guaranteed", "we skip
  the sponsored tag" or "gets you into ChatGPT". Any one of them is a No by itself.
- A `site:host.com/section/` search shows very little (Google may already have dealt with it).
- Open contributor platforms often keep brand-new accounts' posts out of Google; search a few recent titles.

## 4. Links
- In the page source of three existing paid or guest posts, look at the `rel=` part of outbound links.
- Paid, gifted or swapped: every link to the brand needs `rel="sponsored"` or `rel="nofollow"`. If the
  host won't do that on a paid deal: No.
- The clickable text is the brand name, a product name or the bare address. Text stuffed with keywords is
  a pattern Google names as spam. One or two links, pointing where a reader would want to go next.
- An unpaid editorial guest article can carry a brand link in the author bio. If that link is the real
  reason for the post, mark it anyway.
- Ask about links the draft doesn't show: added afterwards, inside images or widgets.

## 5. Content
- Written for the host's readers, useful on its own, still worth reading if the brand were removed.
- Only on this host (syndication aside, below). A reworded copy of the brand's own post is still a copy.
- Signed by a real person with a true bio. Facts with sources, no "number one" claims without proof, no
  hidden text, no lines written for AI tools to pick up.
- Regulated subjects (health, finance, legal, alcohol, gambling, CBD): a lawyer looks before money moves.

## 6. Syndication
- The brand's article republished by a partner: the brand publishes it first. The partner keeps its copy
  out of Google (`noindex`). If they won't, the copy at least carries a canonical tag (the address Google
  treats as the main one) pointing to the original, plus a visible "first published at" line near the top.
- Two to four weeks later, search a sentence in quotes and see which copy Google shows.
- Another site's article republished by the brand: the same in reverse, marked as a republished piece,
  and only if it suits the brand's subjects.

## 7. Press releases
- Only for news a journalist could actually report: a launch, funding, new data, a partnership, a hire.
- Two or three links at most, all marked nofollow or sponsored, with the brand or bare address as text.
  Look at an older release from the same wire service to see what it already does.
- The value is a reporter writing their own story. A release meant to plant a claim for chatbots to echo
  is manipulation, whatever the channel.

## 8. Disclosure
- An unmistakable label before the title, such as "Advertisement" or "Paid content". Soft words like
  "Promoted" don't do the job.
- The author line states the link to the brand ("<name> founded <brand>"). Gifts, fees or discounts in
  exchange for coverage count as a connection too.
- In the US the FTC requires paid and gifted connections to be disclosed, and in the UK and EU paid
  editorial must be clearly marked as advertising. This is not legal advice: check the host's market.
- Google enforces its site reputation rules differently for searchers in some regions. Anyone selling a
  spot as "safe in Europe" has it wrong: the rules still apply. Read Google's current spam policies.

## 9. Value
- Ask the host how many people read that section (site, newsletter, social) and mark the figures as the
  host's own claim. A host that won't share any is telling you something.
- If AI already cites this host's editorial pages for the brand's buyer questions, pitch for coverage
  there instead (Part A).
- Measure with tagged links (UTM tags, labels added to an address so visits show up in analytics),
  referral visits and brand searches in Search Console. Don't count on any ranking value from the link.

## paid-check-<host>.md
```
# Paid placement review: <host>, section <name>, <date>
In short: <one line>
The main risk: <one line>
Verdict: Go | Go with changes | No, because <two or three reasons>
## The offer as sent
- Type, price, what is included
## Who really runs the section
- Author, editing, part of the site, original, quality: pass / not sure / fail, with the post checked
## Red flags seen
## Terms to get in writing
- Link count and marking (sponsored or nofollow), clickable text (brand or bare address)
- Which copy Google should show: not relevant | partner copy kept out (noindex) | partner copy points to
  the original (canonical) with a "first published at" line
- Label "<label>" before the title; author line "<name>, <role>, <brand>"
- The host edits and decides; the piece runs only there; no resale; money back or removal if Google acts on the section
## How to measure it
## Not checked
```
If the owner is the one selling such posts on their own site, run sections 2 to 4 on that section first.
