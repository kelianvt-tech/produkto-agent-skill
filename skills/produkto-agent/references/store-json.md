# store.json by hand (when the catalog can't be read)

Read the homepage, the main collection pages and 5-10 product pages with your web tool, then write:
```json
{"origin": "https://example.com", "platform": "other", "name": "Example", "country": "US", "currency": "USD",
 "description": "<what the store says it sells, its own words>",
 "focus": ["handle-1", "handle-2"],
 "products": [{"title": "...", "handle": "handle-1", "url": "https://example.com/...", "type": "Dog harness",
   "price_min": 59.0, "price_max": 59.0, "options": [{"name": "Size", "values": ["S","M","L"]}],
   "available": true, "description": "<the page's text, its own words>"}]}
```
Only real products (no gift cards, shipping protection, samples). Copy facts word for word.
