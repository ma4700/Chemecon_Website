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
| `.pages.yml` | Pages CMS: media library, the `sections` block list (17 blocks), every collection and settings file. Labels and help text in English; content stays Greek |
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
| `assets/images/logo/` | Logos; favicons are resized from `logo-badge-red-circle.png` (`head/favicons.html`) |
| `static/fonts/` | Self-hosted Roboto / Roboto Slab (woff2, Greek + Latin) and their licences |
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
   names exactly as the partial reads them, English labels and descriptions, and the three shared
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
4. `.pages.yml`: a `collection` (path, `exclude: [_index.md]`, `filename`, `view`, fields with English
   labels and help text; an optional `alt` field next to every non-decorative image, since
   templates fall back to the title) and a `file` entry for the list page
   under «Pages».
5. Menu entry in `data/menu.yml` if it needs one.
6. Guide page in `docs/guide/` and a section in `EDITOR_NOTES.md`, same commit as the field changes.
7. Read the matching pagescms.org/docs page before writing new `.pages.yml` syntax.

Adding a team or supporter **group**: add it to `data/team.yml` / `data/supporters.yml` (with an
`anchor` for supporters) and to the select list in `.pages.yml` (collection field, and for
supporters also the `sponsors` block's `groups` options).

## Deploy pipeline

`.github/workflows/deploy.yml`, adapted from Hugo's GitHub Pages guide.
- Triggers: push to `main` (every CMS Save), `schedule` daily at 03:00 UTC, `workflow_dispatch`
  (Actions tab → "Build and deploy" → Run workflow).
- Jobs: `build` (checkout with full history, configure-pages, download Hugo `HUGO_VERSION` from
  GitHub releases, `hugo build --gc --minify --baseURL <configure-pages base_url>/`, upload
  `./public`) → `deploy` (deploy-pages, environment `github-pages`).
- Repo setting needed: Settings → Pages → Source = GitHub Actions.
- `concurrency: { group: pages, cancel-in-progress: false }`: runs queue one after another; a new
  push waits for the running deploy instead of cancelling it.
- **Why the nightly build:** "upcoming" is decided at build time (`now` in `upcoming-items.html`,
  `action-list.html`). Without a rebuild, a finished event stays "upcoming" until the next Save.
  GitHub disables scheduled workflows after 60 days without commits; re-enable in the Actions tab.
- A failed build leaves the previous site online.

### When Pages deploys hang

(The repo has no record of the incident; write what actually happened here.) What to check:
- Actions tab: runs stuck "Queued" or a `deploy` job waiting. Because of the `pages` concurrency
  group, one stuck run blocks every later one. Cancel the stuck run(s), then run the latest again
  (Re-run, or Run workflow on `main`). The newest commit's build is the only one that matters.
- Settings → Environments → `github-pages`: a pending deployment or protection rule waiting.
- githubstatus.com: Pages / Actions incidents. If GitHub is degraded, wait; don't push repeatedly
  (each push adds another queued run).
- A run that rebuilt nothing new can be cancelled safely: every build is from scratch.

## Moving hosts (org's own server, or chemecon.org)

- The built site is the folder `public/`: plain static files. Any web server can serve it.
- Build for the new address:
  `hugo build --gc --minify --baseURL https://chemecon.org/`. `hugo.toml` has `baseURL = "/"` and
  the workflow overrides it; the absolute URL matters for canonical links, Open Graph, sitemap and
  robots.txt.
- Custom domain on GitHub Pages instead: Settings → Pages → Custom domain. `configure-pages` then
  returns the domain as `base_url`; no code change.
- Own server via CI: replace the `upload-pages-artifact` / `deploy` steps with an upload of
  `public/` (rsync/SFTP, secrets in repo settings), set `--baseURL`, keep the nightly schedule
  (or run `hugo` from cron on the server). Pages CMS keeps working: it only commits to GitHub.
- **Redirects:** old WordPress URLs are `aliases:` in front matter (122 of them, see `docs/PLAN.md`
  section 2). Hugo writes each as a small HTML page with a meta refresh and a canonical link, so
  they work on any static host. For real 301s on your own server, generate server rules from
  the aliases and drop the HTML ones (`disableAliases = true`).
- Check after moving: links under the new root, `sitemap.xml`, `robots.txt`, favicons, the 404
  page (`layouts/404.html` → `404.html`; configure the server to use it).

## Updating Hugo

- Version is pinned once: `HUGO_VERSION` in `deploy.yml` (now 0.171.0). Keep local Hugo the same.
- Steps: read the release notes for deprecations between versions → install the new version
  locally → `hugo --gc --minify` must have zero warnings (deprecations show as warnings) →
  `hugo server`, look at home, an action, a category, ChemExpo, team, supporters, /styleguide/
  (`-D`) → change `HUGO_VERSION` in the same commit as any template fixes.
- The standard (non-extended) build is enough: CSS is plain (css.Build), WebP encoding is built in.
  CLAUDE.md still says "Hugo (extended)".
- Image processing is cached in `resources/_gen/` (ignored); delete it if images look stale.

## Working with the agent (Claude Code)

- `CLAUDE.md` (repo root): the rules the agent reads every session. Stack, editor-friendliness
  rules, code style, commit style, what to ask about. Change it when the rules change.
- `prompts/NN-*.md`: one prompt per build step (00 hello world … 09 pre-launch review).
  Run one with "Run prompts/NN-….md". `prompts/PROGRESS.md` records status, commit ranges and
  open items; the agent updates it at the end of each session. It also holds a reusable
  "fix-up" prompt.
- **Always `git pull` first:** editors commit to `main` through the CMS, so the local copy goes
  stale. Every prompt says so.
- **Push is blocked:** `.claude/settings.json` denies `git push`, `git remote set-url`,
  `git reset --hard`, `git rebase` (Bash and PowerShell). The agent commits locally; the maintainer
  reviews `git log` and pushes. Keep it that way.
- **Design skills:** authority order is `docs/context/DESIGN.md` > taste skill
  (`design-taste-frontend`, layout and finish gate) > impeccable (critique, audit, polish).
  Never `/impeccable init` or `/impeccable document`, no live mode, no second DESIGN.md or
  PRODUCT.md. impeccable is vendored in `.claude/skills/impeccable/` with its agents in
  `.claude/agents/`. Its design hook is **off** (`.impeccable/config.json` → `hook.enabled: false`);
  that file also ignores the "overused font: roboto" rule, because Roboto is the brand font.
- Commit style is part of the documentation: small commits, plain imperative subjects ≤ 50 chars,
  no prefixes; images and imported content in their own commits.
- Before every commit: `hugo --gc --minify` with zero warnings.

## Reading the git history

`git log --reverse --oneline`. Commit ranges per prompt are in `prompts/PROGRESS.md`; each prompt
ends with an "Update progress" commit, and decisions are recorded in `docs/PLAN.md` in commits
named "Record … decisions".

| Range | What |
|---|---|
| 81860d4..983785f | Project notes, CLAUDE.md, hello-world site, deploy workflow, first `.pages.yml` (prompt 00) |
| 0a4c14e..145ad71 | Build plan, sitemap, decisions (01, 01b) |
| 482315e..41c7116 | Scaffold: header, menu, footer from `data/` (02) |
| 1ac803f..f77c57c | Design system: tokens, fonts, section partials, style guide (03) |
| fd59240..7f3020e | Content types: actions, categories, ChemExpo, team, supporters, pages (04) |
| 95f2723..dc64b8b | Pages CMS configuration in Greek (05) |
| acc6337..07e80ad | WordPress import: scripts first, then images and content in separate commits (06) |
| 38ae132..9fc146f | Links, SEO, accessibility, speed, audit fixes (07) |
| 6ed9c0b..6d72a9f | These notes (08) |
| 3e60d89..f031ef8 | Pages CMS labels switched to English; content stays Greek |

Editors' saves are titled "Add / Update / Delete / Rename <file> (<editor name>)" (`commit.templates`
in `.pages.yml`); older ones end in "(via Pages CMS)".
To see why a line is the way it is: `git log -L <start>,<end>:<file>` or `git blame`, then read
that commit's body.
