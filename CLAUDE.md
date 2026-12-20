# CLAUDE.md — project rules for the agent

You are building the new website for **{{ORG_NAME}}**, a nonprofit. The people
who will maintain it after launch are **not programmers**. Every decision
optimises for: (1) volunteers can add/edit/remove content without touching
code, (2) a future developer can read the repo and its history and understand it.

## Read first, every session
- `docs/context/BRIEF.md` — who the org is, goals, audience, languages
- `docs/context/DESIGN.md` — palette, type, tone, references (THIS OVERRIDES the taste skill's own palette/font picks)
- `docs/context/HOMEPAGE.md` — menu and homepage the team asked for (sketch in `assets/sketches/`)
- `docs/context/CONTENT_MODEL.md` — content types, fields, URLs
- `docs/context/OLD_SITE.md` — what exists today and what must be migrated
- `docs/PLAN.md` — the agreed build plan (created in prompt 01)
- `prompts/PROGRESS.md` — what's done

Only read `docs/context/assets/` files when the current task needs them.

## Stack (decided — don't change without asking)
- **Hugo (extended)**, no external theme. Our own templates live in `layouts/`,
  styles in `assets/css/` processed by Hugo Pipes. No Node build step, no
  Tailwind, no JS framework. Vanilla JS only where it earns its place.
- **Pages CMS** (pagescms.org) for editing, configured by `.pages.yml` at the repo root.
  Editors never see Markdown files or Git. Before changing `.pages.yml`, read the
  relevant page of pagescms.org/docs — don't write its syntax from memory.
  Editors commit to `main` through the CMS, so run `git pull` before starting work.
- **Hosting now:** GitHub Pages via GitHub Actions. **Later:** the org's own
  server. So: no GitHub-Pages-only features; all internal links via `relURL`
  / `.RelPermalink` so the site works under a sub-path AND at a domain root.
- Fonts and images are self-hosted. No Google Fonts CDN, no trackers, no cookies
  (GDPR — the org is in the EU).

## Design skill
Use the `taste-skill` / `design-taste-frontend` skill for layout, hierarchy,
spacing, imagery and the finish gate. Two adaptations:
1. Palette, fonts and logo come from `docs/context/DESIGN.md`, not from the skill.
2. The skill expects plain HTML; run its checks against Hugo's built output
   (`hugo --gc --minify` → `public/`, or `hugo server`'s URL).
It's a nonprofit, not a tech product: no shaders, no scroll-jacking, no
gratuitous animation. Respect `prefers-reduced-motion`.

## Design skills
- Authority: `docs/context/DESIGN.md` > taste skill (layout) > impeccable
  (critique, audit, polish).
- Never run `/impeccable init` or `/impeccable document`; never create
  `PRODUCT.md` or a second `DESIGN.md`. Context lives in `docs/context/`.
- Never use impeccable's live mode.
- If skills disagree, follow DESIGN.md and say so in the session summary.

## Editor-friendliness rules
- Pages are built by editors from a **section library** (CONTENT_MODEL.md). Every section
  type = one partial in `layouts/partials/sections/`, one block in `.pages.yml`, one page in
  `docs/guide/`. Add all three together or not at all.
- Everything an editor might change (menus, footer text, contact info, social
  links, homepage sections, partner logos) lives in **content or `data/` files
  exposed in `.pages.yml`** — never hard-coded in templates.
- Every content type has an archetype and a matching `.pages.yml` collection,
  with field labels and help text in the editors' language.
- Images: editors upload one image; templates handle resizing (Hugo image
  processing), `alt` text is a required field.
- Missing optional fields must never break the build or leave empty boxes.
- When you add a content type or editable field, update `docs/guide/` in the same commit.

## Code style
- Small, named partials (`layouts/partials/…`). Comment the *why* at the top of
  each template in one or two lines.
- CSS: custom properties for all tokens in `assets/css/tokens.css`; one file per
  component; mobile-first; no `!important`.
- Accessibility: semantic HTML, visible focus, contrast ≥ 4.5:1, skip link,
  labelled forms, `lang` attribute correct.
- `hugo --gc --minify` must build with **zero warnings** before every commit.

## Git — small commits a person can read
The history is documentation for a human reading `git log` later. Commit the
way a careful developer does by hand: often, small, plainly named.
- **Small:** one small step per commit — usually 5–60 changed lines, rarely
  more than ~100. If a task is bigger, split it into steps (e.g. "Add header
  markup", then "Style the header", then "Add mobile menu toggle").
  Exceptions: imported content and binary files (images, fonts) — commit those
  on their own, never mixed with code.
- **Subject:** short, plain English, imperative, no prefixes, no emoji,
  ≤ 50 characters. Good: `Add footer with contact details`. Bad:
  `feat(layout): implement comprehensive responsive footer component`.
- **Body:** usually none. Add one or two plain sentences only when the *why*
  isn't obvious from the diff. No bullet lists of files, no "This commit…".
- Each commit builds on its own.
- Never commit `public/`, `resources/_gen/`, `.hugo_build.lock`, `node_modules/`, secrets.
- **Never push.** Never rewrite history. The maintainer reviews and pushes.
- End each session by listing the commits you made (hash + subject) and
  anything the maintainer should look at manually.

## When unsure
Ask instead of guessing for: anything affecting URLs, content structure,
legal/privacy text, or the org's name/claims. For purely visual details, decide,
and note the decision in the session summary.
