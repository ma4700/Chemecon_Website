# Prompt 05 — Pages CMS for the whole site

Read `CLAUDE.md`, `docs/PLAN.md`, `docs/context/CONTENT_MODEL.md`, the current `.pages.yml`,
the archetypes and `prompts/PROGRESS.md`. Run `git pull` first.

> The commits named below are milestones, not single commits. Split each into
> small steps as described in CLAUDE.md (usually 5–60 lines per commit).

Before writing config, read the current Pages CMS docs (don't use memory):
pagescms.org/docs → Configuration overview, Collections and files, Media, Fields
(string, text, rich-text, image, select, boolean, date, object, block), Collection views.

Goal: editors can change everything on the site from Pages CMS, in Greek, without
seeing code. The CMS must write exactly the front matter / data the templates read.

## Milestones
1. `Configure media library` — `media` input/output matching the upload folder in PLAN.md.
   Images only (+ pdf if PLAN needs it), URL-safe renaming.
2. `Add page builder to CMS` — the `sections` field as a `block` list, one block per
   section type in the library, field names identical to the partials. Every block has the
   background and spacing options. Image fields always paired with a required alt text.
3. One collection per content type, labels and help text in Greek:
   - Σελίδες (pages, incl. the homepage `content/_index.md` as a file entry)
   - Δράσεις (actions: event date, category select, cover + alt, summary, body, gallery),
     list view sorted by date, newest first
   - ChemExpo (editions)
   - Ομάδα (team members: team select, role, year, alumni)
   - Υποστηρικτές (sponsors: group select, logo + alt, url, featured, active)
4. `Add site settings to CMS` — `data/site.yml` (email, socials, form links, footer text)
   and `data/menu.yml` (menu items, children) as file entries, in Greek.
5. Cross-check: for every archetype/template field there is a CMS field and vice versa,
   and every rich-text field saves Markdown (not HTML). Report the mapping as a table.
6. Remove anything from the old hello-world `.pages.yml` that no longer matches.

Test locally that each archetype still builds with every optional field empty.
Update `docs/guide/` with a short field reference (Greek) per collection.
Update PROGRESS.md. Don't push.

End with the steps I must do in the Pages CMS web app to check it (which collection to
open, what to change, what I should then see after `git pull` + `hugo server`).
