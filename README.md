# Chemecon website

The website of Chemecon, the volunteer association of chemical engineering students at NTUA.
It is a static site built with [Hugo](https://gohugo.io) and our own templates (no theme, no Node
build). Volunteers edit it in [Pages CMS](https://pagescms.org), which commits to `main`; GitHub
Actions then builds and publishes it.

## Run it locally

1. Install Hugo, version 0.171 or newer (the version is pinned in `.github/workflows/deploy.yml`).
2. `git pull` (editors commit to `main` through the CMS).
3. `hugo server`, then open http://localhost:1313/.

Before committing: `hugo --gc --minify` must build with zero warnings. To check the site works
under a sub-path, as on GitHub Pages:
`hugo --gc --minify --baseURL https://example.github.io/Chemecon_Website/`.

## Where things live

| Path | What |
|---|---|
| `hugo.toml` | Site configuration (Greek only) |
| `content/` | Pages and posts, as Markdown with front matter |
| `data/site.yml` | Name, email, social links, form links, footer text |
| `data/menu.yml` | The main menu and the "Join us" button |
| `i18n/el.yaml` | Fixed interface text printed by the templates |
| `layouts/` | Templates; `layouts/partials/` holds small reusable pieces |
| `.pages.yml` | What editors see and can change in Pages CMS |
| `.github/workflows/deploy.yml` | Build and deploy to GitHub Pages: on every push and every night |
| `docs/PLAN.md` | The agreed build plan, sitemap and decisions |
| `docs/context/` | The brief, design rules, content model and old-site notes |
| `prompts/` | The build steps and `PROGRESS.md` |

## Good to know

- All internal links go through `relURL` / `.RelPermalink` (see `layouts/partials/link-url.html`),
  so the site works both under `/Chemecon_Website/` and at the root of chemecon.org.
- Anything an editor might change belongs in `content/` or `data/` and in `.pages.yml`, never
  hard-coded in a template.
- The nightly build keeps date-based lists current. GitHub pauses scheduled workflows after 60
  days without commits; re-enable it in the Actions tab if that happens.
- No trackers, no cookies, no external fonts or scripts.
