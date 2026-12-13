# Prompt 01 — Plan (no code)

Read `CLAUDE.md` and every file in `docs/context/`. Skim the old site export
and assets only enough to understand scope. Load the taste skill and read its
instructions.

Then write `docs/PLAN.md` containing:
1. A one-paragraph summary of what we're building and for whom.
2. Sitemap of the new site (tree of URLs) and which old URLs map to which new ones.
3. The final content model (confirm or adjust `CONTENT_MODEL.md`; list every change you made and why).
4. The section library: confirm or adjust the list in CONTENT_MODEL.md, and say which
   sections each main page (home, about, actions, team, ChemExpo, supporters, contact, join)
   is built from. Follow HOMEPAGE.md for the menu and homepage order.
5. Page-by-page layout notes for: home, a generic page, actions list, an action,
   team, supporters — sections in order, what's editable.
6. Design direction in 6–10 bullets, applying the taste skill to OUR palette and fonts.
7. Risks / open questions for the maintainer (numbered — I'll answer them inline).
8. The commit plan for prompts 02–09: roughly what commits each will produce.

Do not write any site code. Commit `docs/PLAN.md` as
`Add build plan and sitemap`. Then stop and show me the open questions.
