# Prompt 04 — Content types and real pages

Read `CLAUDE.md`, `docs/PLAN.md`, `docs/context/CONTENT_MODEL.md`, `docs/context/HOMEPAGE.md`,
`docs/context/OLD_SITE.md`, `prompts/PROGRESS.md`. Run `git pull` first.

> The commits named below are milestones, not single commits. Split each into
> small steps as described in CLAUDE.md (usually 5–60 lines per commit).

Goal: every menu link leads to a real page built from the section library (prompt 03),
and every content type exists with a few entries. No CMS config yet (that's prompt 05),
but keep field names exactly as in CONTENT_MODEL.md / PLAN.md so the CMS can mirror them.

## 1. Page type
- Archetype for pages: title, description, `sections` list, menu fields.
- A single template that renders `sections` in order through the section partials.
- Decide the upload folder (`assets/uploads/`, so Hugo can resize) and record it in PLAN.md.

## 2. Content types (one milestone each)
For each: archetype, list + single templates using the section partials, and 2–3 entries.
- **Actions** (`/actions/`, category pages like `/actions/seminars/`): event date,
  category, cover, summary, body, gallery. "Upcoming" = event date in the future.
  Use 2–3 real recent actions from the old site's public pages as samples, marked
  `sample: true` in front matter (prompt 06 imports the rest and removes the samples).
- **ChemExpo editions** (`/chemexpo/`, `/chemexpo/<year>/`): the 2023–2026 editions with
  the public facts in OLD_SITE.md (date, venue, theme, participants, external site link).
- **Team members**: structure and templates only, with 2–3 obviously fake sample entries
  (e.g. "Όνομα Επώνυμο", hexagon placeholder). Real people are imported in prompt 06.
- **Sponsors**: data structure, the 8 groups, `featured` flag. 3–4 sample entries using
  plain text placeholders, not real company logos. Real ones come in prompt 06.

## 3. The menu pages, built from sections
Create each page from sections, using the public text of the old site (rewrite lightly,
Greek, no personal data):
- `/about/` — goals (values/icons), timeline 2013–2026; `/about/faq/` — FAQ section
- `/actions/` — category tiles + latest actions
- `/team/` — grouped team members, alumni by year
- `/chemexpo/` — intro + editions
- `/supporters/` — the groups with anchors for the 3 menu items
- `/contact/` — mailto info@chemecon.org + social links from `data/site.yml`
- `/join/` — why join, membership info from the old FAQ, button to the Google Form
  (URL from `data/site.yml`; leave a TODO if unknown)
Add `aliases` for the old URLs from OLD_SITE.md.

## 4. Homepage
`content/_index.md` built from sections in the order in HOMEPAGE.md, including
"Τι τρέχει τώρα;" (right card auto-filled from the next upcoming action or ChemExpo
edition when left empty; upcoming list underneath, excluding that one).

## 5. 404 page
In Greek, with a link home. A good spot for a sticker easter egg later.

Check: `hugo --gc --minify` with zero warnings; click every menu link in `hugo server`
(no 404s); test at phone width. Update PROGRESS.md. Don't push.
List anything you had to leave as TODO.
