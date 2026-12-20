# Chemecon website

The website of Chemecon, the volunteer association of chemical engineering students at NTUA.
A static site built with [Hugo](https://gohugo.io) and our own templates (no theme, no Node
build). Volunteers edit it in [Pages CMS](https://pagescms.org), which commits to `main`; GitHub
Actions then builds and publishes it to GitHub Pages.

## Run it locally

1. Install Hugo 0.171.0 (the version pinned in `.github/workflows/deploy.yml`).
2. `git pull` (editors commit to `main` through the CMS).
3. `hugo server`, then open http://localhost:1313/. `hugo server -D` also shows the style
   guide at /styleguide/.

Before committing: `hugo --gc --minify` must build with zero warnings.

## Documentation

- [docs/MAINTAINING.md](docs/MAINTAINING.md): architecture, where things live, adding section and
  content types, deploys, moving hosts, updating Hugo, working with the agent.
- [docs/guide/EDITOR_NOTES.md](docs/guide/EDITOR_NOTES.md): what editors can do in Pages CMS
  (notes in Greek; the CMS screens are in English, site content in Greek). The per-topic editor guides are in [docs/guide/](docs/guide/).
- [docs/PLAN.md](docs/PLAN.md): plan, sitemap, old → new URLs and decisions.
- [CLAUDE.md](CLAUDE.md) and [prompts/](prompts/): rules and build steps for the coding agent.
