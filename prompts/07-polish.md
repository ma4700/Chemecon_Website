# Prompt 07 — Integrations, SEO, accessibility, performance

Read `CLAUDE.md`, `docs/PLAN.md`, `docs/context/BRIEF.md`, `prompts/PROGRESS.md`.

> The commits named below are milestones, not single commits. Split each into
> small steps as described in CLAUDE.md (usually 5–60 lines per commit).


One commit per item:
- `Add newsletter signup` — use the newsletter platform's embed/link from
  `data/site.yml`; if their embed needs third-party scripts, prefer a plain link/button and
  tell me why. No server code.
- `Add contact section` — per BRIEF.md (mailto or the chosen form service).
- `Add seo and social metadata` — title/description, canonical, Open Graph,
  default share image, `sitemap.xml`, `robots.txt`, structured data for the organisation.
- `Accessibility pass` — keyboard-only walkthrough, landmarks, heading order,
  contrast, alt text, `lang`.
- `Optimise images and css` — check page weight; hero image preloaded; no layout shift.
- Privacy/imprint page if BRIEF.md requires one (text from the maintainer — leave a clear TODO, don't invent legal text).

Finally run the taste skill's full finish gate on: home, a page, news list, an article,
404 — at mobile and desktop widths. Fix and report. Update PROGRESS.md. Don't push.
