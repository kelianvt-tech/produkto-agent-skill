# company.json by hand (when the script can't read the site)

Read the homepage, the about page, the pricing page (if any) and the 5 to 10 pages that matter most
(features, compare, docs, guides, or product pages) with your web tool, then write:
```json
{"origin": "https://example.com", "platform": "other", "mode": "company", "name": "Example",
 "aliases": ["Example App"], "country": "US", "language": "en",
 "description": "<what the company says it does, its own words>",
 "competitors": {"Rival": "rival.example"},
 "not_confused_with": [],
 "sitemap_urls": ["https://example.com/pricing", "https://example.com/compare/rival"],
 "pages": [{"url": "https://example.com/pricing", "kind": "pricing", "title": "...", "h1": "...",
   "meta_description": "...", "structured_data": ["organization"], "text": "<the page's own words>"}],
 "products": [],
 "focus": []}
```
If the site sells products online, set `"mode": "store"` and fill `products` (only real products, no gift
cards, shipping protection or samples) and `focus`:
```json
{"title": "...", "handle": "kit", "url": "https://example.com/...", "type": "Home monitoring",
 "price_min": 100.0, "price_max": 149.0, "currency": "USD", "available": true,
 "description": "<the page's text, its own words>"}
```
`kind` is one of: home, pricing, features, compare, docs, product, collection, service, about, contact,
article, policy, other.
Copy facts word for word.

Older runs may still have `store.json`. The scripts read `company.json` first, then `store.json`.
