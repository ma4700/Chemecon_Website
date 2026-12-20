# Maintaining the Chemecon site (notes for the maintainer)

Reference notes for the next developer, written from the code as of December 2026.
Facts, not a tutorial. Editor-facing notes (Greek) are in `docs/guide/EDITOR_NOTES.md`.

## Architecture

```
 Editors (browser)            Developer (local)
       │                             │
  Pages CMS (app.pagescms.org)    git + hugo server
  reads .pages.yml                   │
       │  one commit per Save        │  git push (maintainer only)
       └──────────────┬──────────────┘
                      ▼
            GitHub repo, branch main
                      │  push / nightly 03:00 UTC / manual
                      ▼
   GitHub Actions: .github/workflows/deploy.yml
   hugo build --gc --minify --baseURL <Pages URL>
                      │  ./public as a Pages artifact
                      ▼
               GitHub Pages (static files)
```

- Hugo (pinned 0.171.0), no theme, no Node, no JS framework. Templates in `layouts/`,
  CSS and JS bundled by Hugo Pipes. Greek only (`locale = "el"`).
- No database, no server code, no cookies, no third-party requests (fonts self-hosted; videos
  load from YouTube/Vimeo only after a click).
- Everything editors change is front matter in `content/` or YAML in `data/`.

## Where things live

| Path | What |
|---|---|
| `hugo.toml` | Config: Greek, `buildFuture = true`, categories taxonomy served at `/actions/<key>/` (taxonomy list page disabled), 12 per page |
| `.pages.yml` | Pages CMS: media library, the `sections` block list (17 blocks), every collection and settings file, all labels in Greek |
| `content/_index.md`, `content/about/`, `contact.md`, `join.md` | Pages built from `sections:` front matter |
| `content/actions/` | Actions (one file each, URL = file name). `_index.md` = the /actions/ page |
| `content/categories/<key>/_index.md` | Action categories (taxonomy term pages). `chemexpo` has `build.render: never` and a `link` |
| `content/chemexpo/<year>.md` | ChemExpo editions. `_index.md` = the /chemexpo/ page |
| `content/team/`, `content/supporters/` | One file per person / supporter. `_index.md` cascades `render: never`, `outputs: [html]` (no single pages, no feed) |
| `content/styleguide.md` | Draft page with every section type; `hugo server -D` → /styleguide/ |
| `data/site.yml` | Name, slogan, tagline, email, social, form URLs, footer text |
| `data/menu.yml` | Main menu (one level of children) and the "Join us" button |
| `data/team.yml`, `data/supporters.yml` | Group order (and supporter group anchors). Must match the select lists in `.pages.yml` |
| `i18n/el.yaml` | Fixed interface strings used by templates (`T "key"`) |
| `archetypes/` | `hugo new` templates for actions, chemexpo, team, supporters, default page |
| `layouts/_default/baseof.html` | Page shell: head, skip link, header, main, footer |
| `layouts/partials/page-body.html` | Any page: title band unless the first section is a titled hero, then sections or Markdown |
| `layouts/partials/sections.html` | Loops `sections`, picks `sections/<type>.html`, wraps in `<section>` with background/spacing/anchor; skips empty output |
| `layouts/partials/sections/` | One partial per section type (17) |
| `layouts/actions/`, `categories/term.html`, `chemexpo/single.html` | Action list/single, category page, edition page |
| `layouts/partials/image*.html` | Upload → resized WebP srcset (`image-data.html`), `<img>` (`image.html`), existence check, lead-image crops (`image-opts.html`) |
| `layouts/partials/upcoming-items.html`, `event-span.html`, `event-date.html` | "Upcoming" logic and date formatting |
| `layouts/partials/link-url.html` | Editor link → URL (relURL for site paths; `join-form` / `partner-form` / `newsletter` → `data/site.yml`) |
| `layouts/partials/head/` | CSS bundle, fonts preload, meta/SEO, Open Graph, Organization JSON-LD, favicons, hero preload |
| `layouts/_markup/render-link.html` | Markdown links: same relURL treatment |
| `assets/css/` | `tokens.css` (all custom properties) + one file per component, imported in order by `main.css` |
| `assets/js/` | `main.js` (bundle entry), `menu.js`, `marquee.js`, `video.js`. Site works without JS |
| `assets/uploads/` | Editor uploads (Pages CMS media `input`); content stores `/uploads/…` |
| `assets/uploads/placeholders/` | Marked placeholder photos; delete once nothing uses them |
| `static/` | Fonts, favicons (copied as-is) |
| `tools/wp-import/` | One-off Python scripts that imported the old WordPress site (see its README) |
| `docs/context/` | Brief, DESIGN.md (palette/type, overrides design skills), homepage, content model, old site |
| `docs/PLAN.md` | Plan, sitemap, old→new URLs, decisions per prompt |
| `docs/guide/` | Editor guides (Greek), one page per area + `EDITOR_NOTES.md` |
| `prompts/` | The build prompts 00–09 and `PROGRESS.md` |

Conventions that matter:
- Every internal URL goes through `relURL` / `.RelPermalink` / `link-url.html`, so the site works
  under `/<repo>/` and at a domain root.
- Image paths are `/uploads/x.jpg` in content; templates do `resources.Get` on `uploads/x.jpg`.
  A missing file renders nothing (no broken image, no build error).
- A section partial outputs nothing when its key field is empty; `sections.html` then drops the
  whole `<section>`.
- Supporters and team use `name`, not `title`, and `website`, not `url` (Hugo reserves `url`).

## Adding a section type

All in one commit (CLAUDE.md: partial + CMS block + guide, together or not at all):
1. `layouts/partials/sections/<type>.html`. Receives `dict "s" <section map> "page" <page>
   "index" <position>`. Read fields from `.s`. Output nothing when the key field is empty.
   Top comment: what it is and its fields.
2. `assets/css/<type>.css` (mobile-first, tokens only, no `!important`) and an `@import` in `main.css`.
3. `.pages.yml` → `components.sections.blocks`: a block whose `name` is exactly `<type>`, field
   names exactly as the partial reads them, Greek labels and descriptions, and the three shared
   fields `{ name: background, component: background }`, `spacing`, `anchor`.
4. `docs/guide/sections.md` (table row) and `docs/guide/EDITOR_NOTES.md` (section table).
5. A sample in `content/styleguide.md`; check `/styleguide/` with `hugo server -D`.
6. `hugo --gc --minify`: zero warnings.

No change is needed in `sections.html`: it finds the partial by name.

## Adding a content type

1. `archetypes/<type>.md` with every field and a comment line.
2. `content/<type>/_index.md` (the list page, usually with `sections:`). If items need no page
   of their own, copy the `cascade` / `outputs` block from `content/team/_index.md`.
3. Templates: `layouts/<type>/single.html` (and `list.html` if the list isn't built from sections),
   plus a card partial or section partial that lists them.
4. `.pages.yml`: a `collection` (path, `exclude: [_index.md]`, `filename`, `view`, fields with Greek
   labels and help text; required `alt` next to every image) and a `file` entry for the list page
   under «Σελίδες».
5. Menu entry in `data/menu.yml` if it needs one.
6. Guide page in `docs/guide/` and a section in `EDITOR_NOTES.md`, same commit as the field changes.
7. Read the matching pagescms.org/docs page before writing new `.pages.yml` syntax.

Adding a team or supporter **group**: add it to `data/team.yml` / `data/supporters.yml` (with an
`anchor` for supporters) and to the select list in `.pages.yml` (collection field, and for
supporters also the `sponsors` block's `groups` options).
