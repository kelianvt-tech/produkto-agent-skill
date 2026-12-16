# Feed fields and product page facts

Google's attribute name first, OpenAI's feed name in brackets where it differs. Read both platforms'
current feed specs before handing a list to a developer; names get added and renamed.

## Feed checklist
| Field | What good looks like | Label when wrong |
|---|---|---|
| `id` (`item_id`) | Stays fixed for each product and each variant. If an export makes new IDs every time, the item's history starts again. | Rebuilt IDs: `Fix now` |
| `gtin`, `brand`, `mpn` | The manufacturer's real barcode and part number on branded goods. Set `identifier_exists` to no just for one-off, custom or handmade goods. | Invented GTIN: `Fix now`. Missing on branded goods: `Fix next` |
| `title` | Brand, what it is, then the details people filter by (model, size, colour, material, what it fits). Example shape: "Northfield Ridge 2 women's insulated jacket, olive, M". No "SALE", no capitals, no keyword lists. | Weak titles on main products: `Fix next` |
| `description` | Written for this product: what it is, the person it suits, the key specs, the box contents. | Same boilerplate on many products: `Worth doing` |
| `price`, `sale_price` | Same as the page and checkout, in one currency; sale start and end dates filled; tax and delivery set up as each country expects. | Price differs anywhere: `Fix now` |
| `availability` | Matches real stock (values: in_stock, out_of_stock, preorder, backorder). Full refresh at least daily, price and stock changes pushed sooner where the platform allows. | Stale stock: `Fix now` on main products |
| Shipping and returns | Set at account level in Merchant Center. In an OpenAI feed: shipping price, whether returns are accepted, the return window and a link to the policy. | Missing everywhere: `Fix next` |
| `item_group_id` (`group_id`) | Shared by all variants of one product; every variant carrying a separate ID, barcode, price, photo and stock level, plus its colour, size, material or pattern. | Variants merged into one item: `Fix next` |
| `image_link` and extra images | A real photo of the actual item, main shot on a plain background, no watermark, promo text or border. Extra shots for scale, detail and use. | Placeholder or stock images: `Fix next` |
| Extra detail | `product_highlight`, `product_detail`, `material`, `size`, `age_group` and similar where the feed accepts them. These answer "X for Y" questions. | `Worth doing` |
| Ratings | Google takes product ratings through its product reviews programme; OpenAI feeds take a review count and an average rating. Use only real, up-to-date figures. | Made-up ratings: refuse |

Without the feed: open 5 product pages and their source, write down what each states for these fields,
and mark the feed itself "not checked".

## Product page facts (main products)
Each of these as HTML text on the page:
- price, stock, the variants on offer
- a specs table: size, weight, materials, capacity, model
- what it works with or fits
- sizing and fit notes
- who it suits, and who would be better off with another product
- contents of the box, care, warranty
- shipping cost and time, and the returns summary, near the buy button
- an opening line that says what the product is, for whom, and the price, in one sentence
- answers to the questions customer support keeps getting, as plain text
- real reviews, dated, part of the page's HTML (not only in an embedded frame), with replies to the negative ones

Checks:
- Price or stock that only appears after scripts run: `Fix now` on main products (many AI crawlers don't
  run JavaScript). Confirm by viewing the page source and searching for the price.
- Facts only inside images, tabs that load later, or PDFs: `Fix next`.
- A fact the brand hasn't stated anywhere: `[ask: ...]`. Never fill it from a similar product.

Hand the writing to **produkto-writer** with this list as the brief.
