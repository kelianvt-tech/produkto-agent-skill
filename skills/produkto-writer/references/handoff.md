# The paste-ready file

Only after the 40-point check passes. You write a file; the owner pastes it into their editor, saves
it as a draft, previews it and publishes it themselves. You never log in, never call a CMS API, never
ask for a password or key, and never publish.

## What every paste file holds
- Which CMS and which kind of item (blog post, page, product, collection item).
- Each field the editor shows, in the order it shows them, with the value ready to copy.
- The body in the format that editor takes (HTML for most, Markdown for static sites).
- Page details kept apart from the body: title, slug, meta description, author, date, tags.
- The markup (JSON-LD, the block of structured data in the page's code) and where to put it.
- Images: file name or link, where each goes, alt text. Missing ones are listed, not pretended.
- The links in the page, and the pages that should link to it.
- The checklist for after pasting.
- Anything the editor can't hold (a table it flattens, a script it strips), with what to do instead.
  Never drop something silently.

If the owner is updating an existing item, list only the fields that change and say "leave as is" for
the rest. Keep its draft or live status as it is unless the owner says otherwise.

## Shopify
- **Blog post** (Online Store > Blog posts): Title; Content (open the editor's HTML view `<>` and paste
  the body HTML); Excerpt; Featured image and its alt text; Search engine listing: page title, meta
  description, URL handle; Author; Blog; Tags; Visibility (keep it Hidden until the owner checks the
  preview).
- **Page** (Online Store > Pages): Title; Content (HTML view); Search engine listing; Visibility.
- **Product:** Title; Description (HTML view); Media alt text; Search engine listing. Price, stock and
  variants are not part of this file.
- Markup: many themes already add article or product markup. After saving, check the preview's source.
  If the markup is already there, don't add a second copy. If the editor strips a `<script>` block,
  note it for the owner (the theme or an app handles it).

## WordPress
- **Post or page** (block editor): Title; body (Options menu > Code editor, paste the HTML, switch back
  to the visual editor and check it); Excerpt; Categories and Tags; Featured image and alt text; slug
  (URL in the post settings); author and date.
- SEO title and meta description go in the SEO plugin's box under the post if one is installed (the
  owner knows which). Without one, list them for the owner to add later.
- Markup: through the SEO plugin's schema setting, or a Custom HTML block if the site allows scripts.
- Save as draft, then Preview.

## Webflow
- **CMS collection item:** Name; Slug; then the collection's own fields (rich text body, summary, main
  image and its alt text, author, date). Ask for a screenshot of the item editor if you don't know the
  field names.
- SEO title and meta description are usually tied to fields in the collection template's page settings:
  fill the fields they point to.
- Markup: in the template's custom code or an Embed element, using the item's fields.
- Save as draft and preview on the staging address.

## Plain HTML, Markdown, or a static site
- A Markdown file with front matter at the top: `title`, `description`, `slug`, `date`, `updated`,
  `author`, `tags`, `image`, `image_alt`, then the body. Or a full HTML file with the `<title>`, meta
  description, canonical link (the address Google should treat as the main one) and JSON-LD in the head.
- The owner or their developer adds it to the site. You don't commit or deploy.

## Any other editor (Squarespace, Wix, Ghost, HubSpot and others)
Ask for a screenshot of the editor's fields, then map each value to a field. If no screenshot, give the
general package: title, slug, meta description, body HTML, excerpt, author, date, tags, images with alt
text, markup, links.

## After pasting (put this checklist at the end of every paste file)
1. Save as a draft, not live.
2. Open the preview. Check headings, tables, lists, images and FAQs look right, with no raw Markdown
   symbols or visible HTML code.
3. View the preview's source and search for: the title, the meta description, the canonical link,
   any `noindex` tag (there should be none), and the markup.
4. Check the markup with Google's Rich Results Test, or with validator.schema.org: paste the code, or
   the live address once it's up. An unpublished draft pasted there is sent to that service, so only
   do it if that's fine.
5. Answer every `[ask: ...]` item and delete the brackets.
6. Publish when happy.
7. After it's live: request indexing in Search Console (URL Inspection) and submit the address in Bing
   Webmaster Tools.

## paste-<cms>.md layout
```markdown
# Paste file: <page> for <CMS>, <item type>
Status to save as: draft
Fields, in editor order:
| Field | Value |
|---|---|
Body (<HTML / Markdown>):
<body>
Markup and where it goes:
<json-ld>
Images:
| Where | File or link | Alt text | Have it? |
Links in the page / pages that should link here:
Not supported by this editor, and what to do:
After pasting: <the checklist>
```
