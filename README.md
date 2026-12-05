# ONE2ONE CARE – public website

Static site served by the Cloudflare Worker `white-wave-10f6`.
- `public/` – the site (Hebrew at root, `en/`, `ru/`, `ar/` translations)
- `tools/` – translation scripts and segment files (run from `tools/` with paths adjusted)

Every push to `main` deploys automatically (Cloudflare Workers Builds, deploy command `npx wrangler deploy`).

Deploys: Cloudflare Workers Builds connected 4.12.2026.
