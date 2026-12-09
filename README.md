# DH Developers landing page

Static site (HTML, CSS and JavaScript, no build step) for DH Developers: Keelson Court, Highbury and Casa Viva.

- `index.html`: the main page, all three developments
- `keelson-court/`, `highbury/`, `casa-viva/`: one landing page per development, for ads and posts
- `tools/build_landing_pages.py`: regenerates the three landing pages (`python3 tools/build_landing_pages.py`). Edit copy, prices and audiences there, not in the generated HTML.
- `vercel.json`: lets each landing page answer at `/<development>/<audience>`
- `images/`: renders, sketches and the DH mark

Deploy on Vercel by importing this repository with the "Other" framework preset and no build command.

## Tracking

- Vercel Web Analytics: enable it in the project's Analytics tab. The page loads `/_vercel/insights/script.js` and sends `whatsapp_click`, `call_click`, `cta_click` and `floorplan_view` events (custom events need a Pro plan).
- Lead source: add `?utm_source=instagram&utm_campaign=post-name` (or `?ref=...`) to links in posts. Every WhatsApp message a visitor sends then ends with `(Ref: instagram / post-name)`, so sales can see which post brought the lead.

## Landing pages and audiences

Each development has its own page, and each page has a version per buyer type from the marketing strategy. The audience can be set in the path or with `?track=`. Unknown values fall back to the first one listed.

| Development | Audience | Link |
|---|---|---|
| Keelson Court | Live in (default) | `/keelson-court` or `/keelson-court/live` |
| Keelson Court | Rental income | `/keelson-court/invest` |
| Keelson Court | Buying from abroad | `/keelson-court/abroad` |
| Keelson Court | Staff housing | `/keelson-court/company` |
| Highbury | Families (default) | `/highbury` or `/highbury/family` |
| Highbury | Renting, want to own | `/highbury/renting` |
| Highbury | Diaspora families | `/highbury/abroad` |
| Highbury | First rental | `/highbury/invest` |
| Casa Viva | Legacy (default) | `/casa-viva` or `/casa-viva/legacy` |
| Casa Viva | Diaspora | `/casa-viva/abroad` |
| Casa Viva | Downsizers | `/casa-viva/downsize` |
| Casa Viva | Portfolio | `/casa-viva/invest` |

The audience changes the headline, the button labels and the form's "Main reason" default. WhatsApp messages from a landing page end with `(Ref: development / audience / source / campaign / content)`, and Vercel Analytics shows page views per path, so each audience link reports separately even on the free plan.

Example ad link: `https://dh-developers-bay.vercel.app/keelson-court/invest?utm_source=instagram&utm_campaign=keelson-invest-dec&utm_content=reel-01`
