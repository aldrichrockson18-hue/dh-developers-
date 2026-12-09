# DH Developers landing page

Static site (HTML, CSS and JavaScript, no build step) for DH Developers: Keelson Court, Highbury and Casa Viva.

- `index.html`: the page
- `images/`: renders, sketches and the DH mark

Deploy on Vercel by importing this repository with the "Other" framework preset and no build command.

## Tracking

- Vercel Web Analytics: enable it in the project's Analytics tab. The page loads `/_vercel/insights/script.js` and sends `whatsapp_click`, `call_click`, `cta_click` and `floorplan_view` events (custom events need a Pro plan).
- Lead source: add `?utm_source=instagram&utm_campaign=post-name` (or `?ref=...`) to links in posts. Every WhatsApp message a visitor sends then ends with `(Ref: instagram / post-name)`, so sales can see which post brought the lead.
