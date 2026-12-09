# ONE2ONE CARE – public website

Static site served by the Cloudflare Worker `white-wave-10f6`.
- `public/` – the site (Hebrew at root, `en/`, `ru/`, `ar/` translations)
- `tools/` – translation scripts and segment files (run from `tools/` with paths adjusted)

Every push to `main` deploys automatically (Cloudflare Workers Builds, deploy command `npx wrangler deploy`).

Deploys: Cloudflare Workers Builds connected 4.12.2026.

## Search engines (SEO) – owner 8.12.2026
After running any build script:
1. `python3 tools/seo_meta.py` – description, canonical, hreflang, Open Graph and titles in every page head (idempotent; block between `<!--o2o-seo-->` markers)
2. `python3 tools/build_sitemap.py` – sitemap.xml + robots.txt
`public/llms.txt` is a short guide to the site for AI search tools – update it when main pages change.
