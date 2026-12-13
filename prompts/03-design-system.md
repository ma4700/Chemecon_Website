# Prompt 03 — Design system and base layout

Read `CLAUDE.md`, `docs/PLAN.md`, `docs/context/DESIGN.md`, `prompts/PROGRESS.md`.
Use the taste skill for this whole prompt (palette/fonts from DESIGN.md, not the skill).

> The commits named below are milestones, not single commits. Split each into
> small steps as described in CLAUDE.md (usually 5–60 lines per commit).


Expected commits:
1. `Add design tokens and base styles`
   - `assets/css/tokens.css` (colours, type scale, spacing, radii, shadows, breakpoints),
     `base.css` (reset, typography, links, focus states), `main.css` importing the rest;
     bundled + fingerprinted via Hugo Pipes.
   - Self-hosted fonts from `docs/context/assets/fonts/` → `static/fonts/` with
     `font-display: swap` and Greek subsets if needed.
2. `Add header, navigation and footer`
   - Logo, main menu from `data/menu.yml`, accessible mobile menu (button +
     `aria-expanded`, works without JS as a fallback), skip link.
   - Footer: contact, social links, newsletter link, legal line — all from `data/site.yml`.
3. `Add section library`
   - Build the section types from CONTENT_MODEL.md as partials in `layouts/partials/sections/`,
     driven by a `sections` list in front matter, with the background/spacing options.
     (prompt 05 exposes them in the CMS.)
   - Each partial starts with a 1–2 line comment on its parameters.
   - A hidden dev-only page (`content/styleguide.md`, `build.render: never` in production
     or excluded via `draft`) showing every partial and colour — useful to future maintainers.

Run the taste skill's checks against the built site at mobile and desktop widths,
fix what it flags, and report the results. Commit fixes as separate small commits.
Update PROGRESS.md. Don't push.
