# Prompt 04 — Content types and templates

Read `CLAUDE.md`, `docs/PLAN.md`, `docs/context/CONTENT_MODEL.md`, `prompts/PROGRESS.md`.

> The commits named below are milestones, not single commits. Split each into
> small steps as described in CLAUDE.md (usually 5–60 lines per commit).


For each content type in the final model, in this order (one commit per type,
e.g. `Add news section with list and article templates`):
- Archetype in `archetypes/`
- List + single templates using the partials from prompt 03
- Image handling: a single `image` partial that resizes to sensible widths,
  outputs `srcset`, `loading="lazy"` (not on the hero), requires `alt`
- Two or three realistic sample entries (marked `draft: true` or clearly sample)
  so the layout can be reviewed. Use real text from the old site where possible.

Then:
- `Build homepage from editable sections` — homepage sections driven by
  `content/_index.md` front matter (hero, intro, featured news, CTA…), each section optional.
- `Add 404 page`.

Decide the upload folder (`assets/uploads` so Hugo can resize, unless there's a
reason not to) and record the decision in PLAN.md. Build with zero warnings.
Update PROGRESS.md. Don't push.
