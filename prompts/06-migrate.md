# Prompt 06 — Migrate content from WordPress

Read `CLAUDE.md`, `docs/PLAN.md`, `docs/context/OLD_SITE.md`, `prompts/PROGRESS.md`.
Input: `docs/context/assets/old-site/wordpress-export.xml` (+ uploads folder if present).

> The commits named below are milestones, not single commits. Split each into
> small steps as described in CLAUDE.md (usually 5–60 lines per commit).


1. `Add wordpress import script`
   - `tools/wp-import/` — a small, readable script (Python standard library, or Node with
     no/minimal deps) that converts the WXR export into our content types: front matter
     matching the archetypes, HTML → Markdown, shortcodes stripped or mapped, images copied
     into the upload folder and links rewritten, `aliases` added for old URLs.
   - A `README.md` in that folder explaining how to re-run it. It is a one-off tool, kept
     for transparency.
2. Run it. Commit the output in separate commits by type, e.g.
   `Import pages from old site`, `Import news posts (2019–2026)`,
   `Import media library` (binary — keep it apart from text changes).
   Only migrate what OLD_SITE.md says to keep.
3. Review pass: open a sample of 10 imported items, fix formatting problems in the script
   (not by hand-editing hundreds of files), re-run, commit as `fix(import): …`.

Report: counts per type, items skipped and why, any broken images/links, and the
old→new URL map. Delete the sample entries from prompt 04 that real content replaces.
Update PROGRESS.md. Don't push.
