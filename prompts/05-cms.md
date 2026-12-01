# Prompt 05 — Pages CMS

Read `CLAUDE.md`, `docs/PLAN.md`, `docs/context/CONTENT_MODEL.md`, `prompts/PROGRESS.md`.
Fetch and read the current Pages CMS configuration docs (pagescms.org/docs) before writing
config — don't rely on memory for the `.pages.yml` syntax.

> The commits named below are milestones, not single commits. Split each into
> small steps as described in CLAUDE.md (usually 5–60 lines per commit).


Commit: `Configure pages cms for editors`
- `.pages.yml` at the repo root:
  - `media` pointing at the upload folder chosen in prompt 04 (input + output paths
    so Hugo and the CMS agree).
  - One `collection` per content type, fields mirroring the archetypes exactly
    (same names, same required-ness), labels and descriptions in the editors' language
    (BRIEF.md), sensible list view (title + date), sorted newest first where dated.
  - `file` entries for `data/site.yml`, `data/menu.yml`, and the homepage `content/_index.md`.
  - Rich-text field for bodies; image fields with a required alt text next to them.
- Cross-check: for every archetype field there's a CMS field and vice versa. List the mapping
  in the session summary.

Then `Add cms field reference` → `docs/guide/` stub (see prompt 08) listing
each collection and what each field does.

Tell me the steps I need to do by hand at pagescms.org (log in with GitHub, install
the GitHub app on this repo only, invite editors). Update PROGRESS.md. Don't push.
