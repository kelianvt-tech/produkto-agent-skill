# Address setup, platforms and hreflang tags

## Choosing an address setup

| Setup | Example | Good for | Watch out for |
|---|---|---|---|
| Folder per version | `brand.com/es/`, `brand.com/en-gb/` | Most brands. One domain, one place to manage, every version shares the domain's standing. | Needs a platform or app that handles folders cleanly. |
| Country domain | `brand.es`, `brand.co.uk` | The strongest signal of one country; brands with local teams or legal entities. | Each domain starts from nothing in Google's eyes, costs more to run, and suits one country, not one language. |
| Subdomain | `es.brand.com` | A version run by another team or on another platform. | Often treated much like a separate site. |
| Language parameter | `brand.com/?lang=es` | Nothing. | Google can end up crawling a single version. When a market relies on this: Fix now. |
| Cookie or script only | same address, language switched in the browser | Nothing. | Crawlers see one language. Fix now. |

Moving an established country-domain setup to folders just for neatness is a migration with real risk and
no clear gain: Leave it unless there's a business reason.

## What common platforms do by themselves
Find out before suggesting tags by hand.
- **Shopify (Markets):** each market can use the main domain, a folder, a subdomain or its own domain. With
  Markets and translated languages published, Shopify adds hreflang tags for those addresses itself.
  Translations come from Shopify's own translation app or another translation app; anything not translated
  shows in the main language, so read a blog post, an information page and a product page in each version.
  Look at how the store points visitors to their market (a suggestion pop-up, or a redirect) and check every
  version still loads directly.
- **WordPress:** multilingual plugins usually write the tags and the language switcher. Two plugins, or a
  plugin plus an SEO plugin, can each write a set: check for doubles.
- **Hosted site builders** (Wix, Squarespace, Webflow and others): those with a built-in multilingual or
  localization feature generally add the tags for the languages set up there. Versions built as separate
  sites or copied pages get none.
- **Custom builds:** ask the developer where the tags come from (templates, sitemap generator, headers).
In every case, record in the output which parts are automatic, so the owner fixes the setting, not the
symptom.

## Language and country codes
- Form: a two-letter language code (ISO 639-1), optionally a hyphen and a two-letter country code
  (ISO 3166-1): `es`, `es-MX`, `fr-CA`, `de-AT`. Writing systems use a four-letter script code:
  `zh-Hans`, `zh-Hant`. Upper or lower case both work.
- A country alone is not valid: `AT` is wrong, `de-AT` is right.
- Mistakes to look for:

  | Written | Problem | Use |
  |---|---|---|
  | `en-UK` | `UK` is not the country code, so it's ignored | `en-GB` |
  | `uk` | means Ukrainian | `en-GB` for British English |
  | `jp` | not a language code | `ja` |
  | `cn` | not a language code | `zh-CN` or `zh-Hans` |
  | `se` | Northern Sami, not Swedish | `sv` |
  | `dk` | a country, not a language | `da` |
  | `gr` | a country, not a language | `el` |
  | `en_GB` | underscore | `en-GB` |
  | `es-419`, `EU`, `UN` | not supported by Google | list the real countries, or plain `es` |

- A code that doesn't match the page's actual language (`fr` on a page written in English): Fix now.
- Google detects a page's language from its visible text and ignores the `lang` attribute for that. Keep
  `lang` right anyway: screen readers, browser translation and other engines use it.

## How a set of tags must look
Picture a "cluster": the same page in each version. For every page in a cluster:
- It lists itself.
- It lists every other version of the same page, the same list on every member. Note each missing link in
  either direction as an address pair (A lists B, B doesn't list A). Pairs that don't point back are
  ignored; the pairs that do keep working.
- Every address listed loads (200), is indexable, isn't blocked in robots.txt, and is exactly its own
  canonical (same https, host and trailing slash). Listed addresses that redirect or error: Fix next, Fix
  now if a whole template does it.
- Only one address per code in a cluster. Two pages both claiming `es-MX`: Fix now.
- Each listed address is the same page in the other version. Pointing every page's Spanish alternate at the
  Spanish homepage is wrong; when no equivalent exists, leave that language out of that cluster.
- `x-default` is optional: one per cluster, for a language picker page or the version for everyone else.
- Full addresses with `https://`. Versions may live on other domains.

Example for a pricing page in three versions. Every one of the three pages carries all four lines:
```html
<link rel="alternate" href="https://www.yourbrand.com/plans/" hreflang="en" />
<link rel="alternate" href="https://www.yourbrand.com/es/planes/" hreflang="es" />
<link rel="alternate" href="https://www.yourbrand.com/es-mx/planes/" hreflang="es-MX" />
<link rel="alternate" href="https://www.yourbrand.com/plans/" hreflang="x-default" />
```

## Where the tags can live
- **HTML head:** simple for a handful of versions; heavy past about twenty.
- **HTTP `Link` header:** for PDFs and other files without HTML.
- **XML sitemap** (`xhtml:link` entries): best for big sites and many versions, ideally generated by the
  system that knows the canonicals.
Pick one per set of pages. Two that disagree: Fix now. Two that agree: Worth doing, drop one.

Google's reading of the head ends early if something that belongs in the body turns up there, such as
an `<img>` or `<iframe>` added by a script or chat widget. Tags placed below it never get read: Fix now.

## Things not to recommend
- Search Console's old International Targeting report: Google retired it in 2022, so errors are found by
  checking pages or with a crawler.
- Geo meta tags: Google ignores them.
- Translating only the menu around untranslated content.

## Fetching without a location
Request each version with no cookies and no `Accept-Language` header (a plain fetch does this), ideally
from outside the market. Each must answer 200 with its own content. A root address that picks a version for
the visitor is fine as long as each version can still be opened by its own address; that root address is
then the natural `x-default`. Remember an explicit choice in a cookie and offer a "View the Spanish site?" banner that can be closed.

## Templates

### `international.md`
```markdown
# International check: <site> (<date>)

**In short:** <a sentence>
**Biggest issue:** <a sentence, with the markets it hits>
**Start with:** <one concrete action>

## Markets
| Code | Address pattern | Currency | What differs |
|---|---|---|---|

Setup: <folders / country domains / subdomains / mixed> · Platform: <name, what it does by itself>
Tags declared in: <HTML / header / sitemap / mixed> · Clusters checked: <n> across <page types>

## Fixes
- Fix now: <problem in plain words (the term)>. Markets: <...>. Pages: <type, count>.
  Evidence: observed / from a tool / guessed, <address pair or code seen>.
  Fix: <the exact change, at the template, app setting or sitemap generator>.

## Wrong version showing
| Market | Gets shown | Should be | Source |
|---|---|---|---|
| <country> | <address> | <address> | Search Console / AI answer / not checked |

## Leave it
- <looks off>: <why it's fine>

## Not checked
- <item>: <how to check it>

## Next
- <Produkto skill>: <why>
```

### `setup-plan.md` (new markets)
```markdown
# Setup plan: <market> for <site>
- Address setup and why: <...>
- Codes: <...>, x-default: <address>
- Where the tags live: <HTML / sitemap>, generated by: <platform, app or developer>
- Switcher: <links to the same page in each version, remembers the choice>
- Redirect policy: suggest with a banner, never force; every version reachable directly
- Local facts to confirm: currency [ask: ...], delivery [ask: ...], returns [ask: ...], legal text [ask: ...]
- Research still needed: local searches and buyer questions (produkto-content-plan), local lists and review sites (produkto-lists, produkto-reviews)
- Launch checks: every version loads without cookies; tags valid and returned; canonicals self; once Google has recrawled, the Search Console country filter shows the new version getting the impressions
```
