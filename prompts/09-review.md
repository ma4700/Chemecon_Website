# Prompt 09 — Pre-launch review (read-only first)

Read `CLAUDE.md`, `docs/PLAN.md`, `prompts/PROGRESS.md`.

> The commits named below are milestones, not single commits. Split each into
> small steps as described in CLAUDE.md (usually 5–60 lines per commit).


Do NOT change anything yet. Review the whole repo as a skeptical senior developer and
produce `docs/REVIEW.md`:
- Build: zero warnings? Works under a sub-path and at domain root?
- Every `.pages.yml` field ↔ archetype ↔ template — any mismatch?
- Would an editor be able to break the layout with any field (empty, very long text,
  huge image, missing image)? Test each by making temporary content, then remove it.
- Hard-coded text that should be editable.
- Dead code, unused partials/CSS, TODOs left.
- Old URLs: all redirected?
- Accessibility and taste-skill gate results.
- Security/privacy: third-party requests made by any page (list them).

Rank findings: must-fix before launch / should-fix / nice-to-have.
Commit `Add pre-launch review` and STOP. I'll tell you which findings to fix.
