# Accor Developer Portal on Fern

Rebuild of developer.accor.com (44 OpenAPI specs, 45 APIs) in [Fern](https://buildwithfern.com).

- Live: https://arlemi-postman.docs.buildwithfern.com
- Fern org: `arlemi-postman` (see `fern/fern.config.json`)
- Local preview: `cd fern && fern docs dev --port 3456 --backend-port 3457`
- `build/` and `crawl/` hold the scraping and conversion scripts used to generate `fern/`.

## CI
`.github/workflows/fern-docs.yml` runs `fern check` on every PR, publishes a preview for PRs, and deploys to production on push to `main`.
It needs a repository secret `FERN_TOKEN` (create with `fern token`).
