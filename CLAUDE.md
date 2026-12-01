# Project notes

## Git workflow
- Commit and push all changes directly to `main`. No feature branches or pull requests.

## Indexing: this site must never be indexed
- `vercel.json` sends `X-Robots-Tag: noindex, nofollow, ...` on every route. Do not remove it or narrow its `source`.
- Every HTML page must also include `<meta name="robots" content="noindex, nofollow">` in `<head>`.
- Do not add a `robots.txt` that disallows crawling: it would stop crawlers from seeing the noindex signals. Do not add a sitemap.
