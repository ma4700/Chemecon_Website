# Prompt 08 — Reference notes for the maintainer (guides are rewritten by hand later)

Read `CLAUDE.md`, `docs/PLAN.md`, `.pages.yml`, the archetypes, `layouts/`,
`.github/workflows/`, `prompts/PROGRESS.md`. Run `git pull` first.

> Milestones, not single commits. Small commits as in CLAUDE.md.

The maintainer will rewrite the final guides himself. Your job is accurate, complete,
plain notes he can rewrite from. Facts over prose; short bullet points; no marketing tone.
Everything must match the code as it is now — read the files, don't rely on PLAN.md alone.

## 1. `docs/guide/EDITOR_NOTES.md` (Greek)
What an editor can do in Pages CMS, task by task. For each task: where to click
(collection/file name exactly as shown in the CMS), which fields matter, what happens after Save.
- Logging in; inviting a new editor (manager side)
- Adding / editing / deleting an action (event date, category, cover + alt, gallery);
  how "upcoming" and "Τι τρέχει τώρα;" work (incl. the 1-card auto-fill rule)
- Building a page from sections: add, reorder, remove; every section type with its
  fields and options (background, spacing) in one table
- Menu, footer, email, social links, form links (Ρυθμίσεις)
- Team members and alumni; sponsors (groups, featured, active)
- ChemExpo editions
- Images: where they go, sizes that work, alt text
- Save → rebuild → live in ~1–2 minutes; where to see a failed build
- Undo: CMS history / asking the maintainer
- Known limits and pitfalls (e.g. empty list items can't be saved; pasting from Word)

## 2. `docs/MAINTAINING.md` (English)
For a future developer:
- Architecture in a short text diagram; where everything lives (folders and key files)
- Adding a section type or content type: partial + archetype + `.pages.yml` + guide notes
- Deploy pipeline (GitHub Actions → Pages), the daily rebuild, what to do when Pages
  deploys hang (the queue problem we had), moving to the org's own server or chemecon.org
  (`public/` is the whole site; baseURL change; redirects)
- Updating Hugo (the pinned version in the workflow)
- Working with the agent: CLAUDE.md, prompts/, the push block, the design-skill rules
  (DESIGN.md > taste > impeccable, impeccable hook off), `git pull` before every session
- Reading order of the git history

## 3. Root `README.md`
Short: what this is, how to run it (`hugo server`), links to the two files above.

Update PROGRESS.md. Don't push. End by listing anything in the code that looked
unclear or inconsistent while writing the notes.
