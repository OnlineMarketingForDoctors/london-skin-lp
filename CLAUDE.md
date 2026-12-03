# Project notes

## Git workflow
- Commit and push all changes directly to `main`. No feature branches or pull requests.

## Indexing: this site must never be indexed
- `vercel.json` sends `X-Robots-Tag: noindex, nofollow, ...` on every route. Do not remove it or narrow its `source`.
- Every HTML page must also include `<meta name="robots" content="noindex, nofollow">` in `<head>`.
- Do not add a `robots.txt` that disallows crawling: it would stop crawlers from seeing the noindex signals. Do not add a sitemap.

## Tracking
- Every page (the index, `/thank-you/` and each landing page template) has the Google Tag Manager snippet for `GTM-PTM7J395` immediately after `<head>`. New pages must include it; the build fails if a landing page is missing it.

## Building the landing page
- The site root `index.html` is a hand-written list of landing pages. Add a card there for every new landing page.
- Each landing page lives in its own folder with a slug: `/dermatology/` and `/paediatric-dermatology/`. These `index.html` files are generated: do not edit them by hand.
- Per page: markup and copy in `src/<slug>.template.html`, data (reviews, consultants and their bios, treatments, FAQs) in `src/pages/<module>.py`. Shared rendering lives in `src/build.py`; all dermatologists are in `src/team.py` (pages pick and order them with `TEAM_IDS` and can override bios with `TEAM_OVERRIDES`).
- To add a landing page: copy a template and a `src/pages/` module, set `SLUG`, add the module to `PAGES` in `src/build.py`, and add a card to the root `index.html`.
- After any change run `python3 src/build.py` and commit the regenerated files.
- The paediatric page lists the 11 dermatologists the live Find a Dermatologist page shows for "Child (Under 18)".
- Styles: `assets/css/styles.css`. Scripts: `assets/js/main.js`. Images are WebP in `assets/img/` (large + `-sm` variants).
- The build fails if an em dash appears in the output: copy must not use em dashes.
- No links to the main website (thelondonskinandhairclinic.com) on landing pages: condition tiles and chips are information only, and consultants have no profile links. The build fails if the domain appears.
- No prescription medicines on landing pages, including in reviews (reviews must stay verbatim, so leave out any that mention medicines). The build fails on terms such as isotretinoin, steroid, biologic, prescription, dispensary, medication, ointment or injection (see `BANNED` in `src/build.py`).
- Every booking button links to Pabau online booking, written as `<!--BOOKING-->` in templates and `src/team.py`. The shared link is `BOOKING_URL` in `src/build.py`; a page can set its own `BOOKING_URL` in its `src/pages/` module (the dermatology page does). The thank-you page has the shared link written in directly. Keep the link without `_gl` tracking parameters. The build fails if a booking link is left pointing at the page.
- `/thank-you/` (`thank-you/index.html`, hand-written) is the confirmation page for the enquiry form. It is not linked from the index; any redirect to it is set in the LeadConnector form settings, not in this repo.
- The enquiry section at the bottom (`#enquiry`) embeds the LeadConnector "LP Form" (`zcqi28LiamlKmCdockb1`) with `form_embed.js`, which sets the iframe height to fit the form. Do not give the iframe or its container a fixed height. Heading and paragraph sit above it, the phone line below.
