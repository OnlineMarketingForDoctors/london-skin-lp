# Project notes

## Git workflow
- Commit and push all changes directly to `main`. No feature branches or pull requests.

## Indexing: this site must never be indexed
- `vercel.json` sends `X-Robots-Tag: noindex, nofollow, ...` on every route. Do not remove it or narrow its `source`.
- Every HTML page must also include `<meta name="robots" content="noindex, nofollow">` in `<head>`.
- Do not add a `robots.txt` that disallows crawling: it would stop crawlers from seeing the noindex signals. Do not add a sitemap.

## Building the landing page
- The site root `index.html` is a hand-written list of landing pages. Add a card there for every new landing page.
- Each landing page lives in its own folder with a slug, e.g. `/dermatology/` is `dermatology/index.html`.
- `dermatology/index.html` is generated. Edit `src/index.template.html` (markup) and `src/build.py` (reviews, treatments, FAQs, insurers) or `src/team.py` (the 23 consultant dermatologists, from the live Find a Dermatologist page), then run `python3 src/build.py` and commit the regenerated file.
- Styles: `assets/css/styles.css`. Scripts: `assets/js/main.js`. Images are WebP in `assets/img/` (large + `-sm` variants).
- The build fails if an em dash appears in the output: copy must not use em dashes.
- Before/after cards are placeholders until real patient photos (with consent) are supplied.
- The booking form posts JSON to `data-endpoint` on the form when set; otherwise it opens a pre-filled email to the clinic.
