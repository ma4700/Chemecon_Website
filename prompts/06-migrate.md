# Prompt 06 — Migrate content from the old WordPress site

Read `CLAUDE.md`, `docs/PLAN.md`, `docs/context/OLD_SITE.md`, `prompts/PROGRESS.md`. Run `git pull` first.

> The commits named below are milestones, not single commits. Split each into
> small steps as described in CLAUDE.md (usually 5–60 lines per commit).

Source: the old site's **public** REST API — no WordPress export, no login.

## Privacy rules (strict)
- Only these endpoints, paged with `per_page=100&page=N`:
  `https://chemecon.org/wp-json/wp/v2/posts`, `/pages`, `/categories`, `/media`.
- One exception, for the team only: the public HTML page `https://chemecon.org/about/team/`
  (fetched once, plus the photo files it shows). Nothing else outside the endpoints above.
- **Never** fetch `/users`, `/comments` or anything needing a login.
- Raw downloads go to `docs/context/assets/old-site/` (git-ignored — check `.gitignore`
  before downloading). Never commit them.
- Drop the `author` field. Don't import comments. Skip the `test` page and other junk.

## Steps
1. `Add WordPress import script`
   - `tools/wp-import/` — a small, readable script (Python standard library, or Node with no
     dependencies) that downloads the endpoints above into the ignored folder, then converts
     posts into our action type (category mapped per CONTENT_MODEL.md, date, cover image from
     `featured_media`, summary from `excerpt`, body HTML → Markdown, Elementor/shortcode junk
     stripped) and adds `aliases` for old URLs.
   - Downloads images used by imported content into the upload folder and rewrites links.
   - `README.md` in that folder: how to re-run it. Kept for transparency.
2. Run it. Commit output separately by type: `Import actions from old site`,
   `Import images from old site` (binary — never mixed with code or text).
   Pages (about, supporters, ChemExpo) are rebuilt by hand with sections — import their
   text only where PLAN.md says so. The team is imported in step 3.
3. `Add team page import` — a second small script in `tools/wp-import/` that reads the saved
   copy of `/about/team/` and writes one file per person in `content/team/` (name, role, team
   mapped to the group list in CONTENT_MODEL.md, academic year, alumni yes/no, photo + alt text
   "Φωτογραφία: <name>"). Photos go to the upload folder; a person without a photo gets no photo
   field (the template shows the hexagon placeholder). Take only what the page shows: no emails,
   no profile links. Commit the people (`Import team and alumni`) and the photos
   (`Import team photos`, binary) separately. Report roles that didn't map to a group.
4. Review 10 imported items, fix problems in the script (not by hand-editing many files),
   re-run, commit as small fixes.
5. Search the imported content for `@` and phone numbers; report anything that looks like
   personal data instead of committing it.

Report: counts per category, items skipped and why, broken images/links, old→new URL map.
Delete sample entries that real content replaces. Update PROGRESS.md. Don't push.
