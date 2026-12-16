# store.json by hand (when the script can't read the site)

Read the homepage, the about page, the pricing page (if any) and the 5 to 10 pages that matter most
(product, service, category or guide pages) with your web tool, then write:
```json
{"origin": "https://example.com", "platform": "other", "mode": "brand", "name": "Example",
 "country": "US", "currency": "USD", "language": "en",
 "description": "<what the brand says it does, its own words>",
 "pages": [{"url": "https://example.com/about", "kind": "about", "title": "...", "h1": "...",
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
`kind` is one of: home, product, collection, service, pricing, about, contact, article, policy, other.
Copy facts word for word.
