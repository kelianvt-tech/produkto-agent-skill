# Image checks

Images do three jobs in search: being understood (alt text, nearby text, file name), being found (in the
HTML, crawlable, a good share preview) and not slowing the page (size, format, how they load).

## Free ways to see each image
- Chrome DevTools > Network, filter "Img": format, bytes sent, dimensions.
- In the DevTools Console, list every image with its alt and sizes:
  ```js
  [...document.images].map(i => [i.currentSrc, i.alt, i.naturalWidth + 'x' + i.naturalHeight,
    i.clientWidth + 'x' + i.clientHeight, i.loading, i.getAttribute('fetchpriority')])
  ```
- PageSpeed Insights (phone) names the largest image on screen (the LCP element, the main thing that
  loads first) and flags image problems.
- LinkedIn's Post Inspector and Facebook's Sharing Debugger show the share preview.
- With only the page source: check the `<img>` tags and `og:` tags, mark the rest "not checked".

## Inventory columns
`file | format | bytes | natural size | shown size on a phone and on a laptop | alt | loading | fetchpriority | width/height set | inside a link? | <img> or CSS background | job`

## Alt text by the image's job
| Job | Alt text |
|---|---|
| Content (shows something that matters here) | Say what it shows that matters on this page, in one short sentence |
| Decorative (divider, background flourish) | `alt=""`: empty, not missing (a missing alt makes screen readers read the file name) |
| Inside a link or a button | Where it goes or what it does ("Open the size guide"), not what the picture looks like |
| Picture of text | The text itself |
| Chart | A short alt, with the numbers in the text or a table nearby |
| Product photo | Product name, variant and what the angle shows ("Ridge jacket in olive, hood up, side view") |

Flags: missing alt on content images, or alt that's a file or camera name: `Fix next`. One alt text
repeated across all product photos, or the search phrase stuffed into each one: `Fix next` (it hurts
accessibility and can read as spam). Alt on decorative icons: `Worth doing`, set to empty. An image that
is the only thing inside a link and has an empty alt, so the link has no name: `Fix next`. Write for
people; include a search phrase only when it honestly describes the picture. Never write alt for an image
you can't see: mark it "needs a look".

## File names
Lower case, words joined by hyphens, describing the image: `ridge-jacket-olive-front.jpg`, not
`DSC_0193.jpg`. Set the rule for new uploads. Don't rename images that already get image search traffic
(Search Console > Performance > search type Image) unless the old URLs are redirected.

## The main image (LCP)
- Never `loading="lazy"` on it. Give it `fetchpriority="high"` and a plain `src` in the HTML, not swapped
  in by a script or set as a CSS background.
- If it has to stay a CSS background or arrives late, preload it with a `<link rel="preload">` tag
  (as="image", fetchpriority="high"; for responsive images also imagesrcset and imagesizes), or move it
  into an `<img>`.
- Lazy loading on the main image: `Fix now` if the phone LCP in field data (real visitors) is over 2.5
  seconds (Google's "good" line), else `Fix next`.

## Size and format
- The file should be no wider than about twice the widest size it is shown at. A 4,000 px photo shown
  at 900 px wastes bytes in any format; size fixes usually save more than format changes.
- Give `srcset` several widths and set `sizes` to the width the layout really uses. Watch for
  `sizes="100vw"` on an image that only fills part of the screen: every device then downloads a much
  bigger file than it shows.
- Photos: serve AVIF or WebP, keeping JPEG as the fallback (`<picture>`, or the CDN choosing per
  browser). Flat graphics and screenshots: WebP, or PNG if it needs a transparent background. SVG for
  logos and icons.
- Large animated GIFs: turn them into a short muted video that loops (MP4 or WebM).
- To confirm the CDN really sends the newer format, check the `content-type` header the server answers
  with; the file ending can lie.

Pattern for an image further down the page:
```html
<picture>
  <source srcset="/img/ridge-detail-640.avif 640w, /img/ridge-detail-1280.avif 1280w" type="image/avif" sizes="(min-width: 1000px) 600px, 92vw">
  <img src="/img/ridge-detail-640.jpg" srcset="/img/ridge-detail-640.jpg 640w, /img/ridge-detail-1280.jpg 1280w" sizes="(min-width: 1000px) 600px, 92vw" width="1280" height="853" loading="lazy" decoding="async" alt="Close-up of the Ridge jacket's taped zip and storm flap">
</picture>
```
For the main image: the same, without `loading="lazy"`, with `fetchpriority="high"`.

## Layout shift and loading
- Set `width` and `height` on each `<img>` to its real proportions (a CSS `aspect-ratio` works too) and
  let CSS scale it (`max-width: 100%` with automatic height). Images near the top without them:
  `Fix next`.
- `loading="lazy"` for images below the first screen on a phone.
- Script lazy loaders that keep the real URL in `data-src`: check Search Console's URL Inspection shows
  the real image URLs in the crawled HTML. If they're missing, use the browser's own `loading="lazy"`
  instead (`Fix next`).

## Being found
- Google picks up images from `<img>` tags, including those in a `<picture>`, but not from CSS
  backgrounds. So a main image, or any image the brand wants found in image search, belongs in an `<img>`.
- Image URLs return 200, aren't blocked by robots.txt (a separate image host has its own robots.txt:
  read it), have no `noindex` header, need no cookie.
- One URL per image, reused everywhere it appears, without random query strings.
- Each image sits beside the words it belongs with, below a fitting heading.
- An image sitemap only helps when images load by script, live on another host, or the brand gets real
  value from image search. Only `<image:image>` with `<image:loc>` is still read.

## Share preview and preferred image
- `og:image` with a full URL, an image 1200 x 630 px or larger in the same wide shape (1.91 to 1), JPEG or
  PNG, plus `og:image:alt`, and `twitter:card` set to the large-image card.
- Key pages with no share image, or only the logo: `Fix next`.
- Allow big previews in Google with the robots meta tag value `max-image-preview:large`.
- To suggest a page's main image to Google: `og:image`, or the `image` property of the main thing the
  page's markup describes. Pick a real photo, not a logo or a picture full of text.

## If the brand sells products online
- Each product gets a set of photos. The first is the product alone on a plain background, without
  watermark, promo text or frame (Merchant Center refuses those as the main image: check its current
  rules). After it come other angles, close-ups, something that shows scale, and the product being used,
  all large enough to zoom.
- Each variant (colour, finish) has its own photos and alt text that names the variant.
- Use one identical main image on the page, in the feed and in the Product markup.
- On collection pages, each thumbnail is an `<img>` whose alt names its product.

## Output: `images.md`
1. Page-level: main image (file, lazy or not, fetchpriority, phone LCP from field data or "not
   checked"), total image weight on a phone, the largest file, share image.
2. Fixes in order: file, problem in plain words, evidence, exact change (before and after markup when it
   changes).
3. Alt-text batch: `file URL | job | current alt or MISSING | new alt`.
4. Leave it, and what you couldn't check.
