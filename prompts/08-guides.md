# Prompt 08 — Guides (editors + next developer)

Read `CLAUDE.md`, `docs/PLAN.md`, `.pages.yml`, `prompts/PROGRESS.md`.

> The commits named below are milestones, not single commits. Split each into
> small steps as described in CLAUDE.md (usually 5–60 lines per commit).


Two audiences, two documents:

1. `Write editor guide` → `docs/guide/` (in the editors' language per BRIEF.md)
   Written for someone who has never heard of Git. Short sentences, numbered steps,
   one task per page:
   - Logging in to Pages CMS (first time + every time)
   - Writing and publishing a news post (with screenshots placeholders `![](…)` named
     `guide-01-login.png` etc., and a list of screenshots I need to take)
   - Editing a page; adding a page to the menu
   - Adding/replacing images; writing good alt text (3 examples)
   - Changing footer/contact/social info
   - Unpublishing / deleting content
   - "I published and nothing changed" — how long a deploy takes, where to see it
   - "I broke something" — how to undo (the CMS history / ask the maintainer)
   - Do's and don'ts (image sizes, title length, no pasting from Word with formatting)
2. `Write maintainer handover` → `docs/MAINTAINING.md`
   For the next developer: architecture in one diagram (text), where everything lives,
   how to add a content type (archetype + templates + `.pages.yml` + guide — the 4 places),
   updating Hugo, the deploy pipeline, moving from GitHub Pages to the org's own server
   (build artefacts are just `public/`), and the reading order for the git history.

Update the root `README.md` to link both. Update PROGRESS.md. Don't push.
