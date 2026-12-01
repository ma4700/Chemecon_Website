# Prompt 02 — Extend the scaffold

Read `CLAUDE.md`, `docs/PLAN.md`, `prompts/PROGRESS.md`. Run `git pull` first.

The hello-world site from prompt 00 already builds and deploys. Grow it into the real
skeleton, in small commits as described in CLAUDE.md:

- If PLAN.md says the site is bilingual, set up Hugo's multilingual config now
  (retrofitting later is painful) and tell Pages CMS about it (pagescms.org/docs →
  Localization).
- Add `data/site.yml` and `data/menu.yml` with the structure from CONTENT_MODEL.md, real
  values from BRIEF.md where known, clear TODOs otherwise. Make the layout read the site
  name and menu from them. Expose both files in `.pages.yml`.
- Add a daily schedule trigger to the deploy workflow (for date-based listings later).
- Add a developer `README.md`: what this is, how to run it (`hugo server`), where things live.

Build with zero warnings. Test under a sub-path. Update PROGRESS.md. Don't push.
