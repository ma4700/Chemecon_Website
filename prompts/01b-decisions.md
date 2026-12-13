# Prompt 01b — Apply the maintainer's answers to the plan

Read `CLAUDE.md`, `docs/PLAN.md` and `docs/context/`. Run `git pull` first.
No site code in this session — only docs.

## 0. Housekeeping
If `git status` shows uncommitted changes to `CLAUDE.md`, `docs/context/`, `prompts/` or
`.gitignore`, commit them first, as they are:
1. `Add logos, palette and homepage sketch` — only `docs/context/assets/`
2. `Add site context from team notes` — everything else
Make sure `.gitignore` contains `docs/context/assets/old-site/`.

## 1. Decisions (answers to the open questions in PLAN.md)
1. **Language:** Greek only. No English version, no multilingual config. Keep all
   user-facing strings in templates in one place (Hugo `i18n/el.yaml`) so English could be
   added later, but don't build anything else for it.
2. **Editor language:** Greek — CMS labels, help text and the editor guide.
3. **Contact:** plain `mailto:info@chemecon.org` link (address in `data/site.yml`). No form, no form service.
4. **Fonts:** headings **Roboto Slab**, body **Roboto**. Both self-hosted woff2 with
   Greek + Latin subsets. (The old site used Poppins for headings, which has no Greek glyphs.)
5. **Addresses:** confirmed — `/join/`, `/team/`, `/supporters/`, `/about/faq/`,
   `/actions/podcast/`, `/chemexpo/<year>/`. Old paths redirect via Hugo `aliases`.
6. **Team page:** keep the same as the old site — current members by team with photos,
   alumni by year with photo, name and role. Each person must be easy for editors to remove
   (one entry per person).
7. **Instagram card:** editor-uploaded images + "Follow @chemecon_ntua" link. No embed.
8. **Action lists:** drop the hand-picked option. Keep latest, upcoming and by category.
   The "Two cards" section stays the way to highlight specific things.
9. **Privacy page:** none for now. Don't create `/privacy/` and don't link to it.
10. **Social links:** Instagram only for now (`instagram.com/chemecon_ntua`). Keep the other
    networks as empty fields in `data/site.yml`; the footer shows only links that are filled in.
11. **Supporters menu:** one `/supporters/` page; the three menu items jump to anchors on it.
    The other five groups appear on the page only.
12. **Event date:** replace the "upcoming" checkbox with an event date field. Future dates show
    under "Τι τρέχει τώρα;" and upcoming lists; past ones move to past lists on the daily rebuild.
13. **Domain:** final site at the root of chemecon.org. Until then GitHub Pages under
    `/Chemecon_Website/`; links must work in both.

## 2. Update the docs (small commits, one topic each)
- `docs/PLAN.md`: add a "Decisions" section with the list above (short), remove the answered
  questions, and adjust sitemap, content model and section notes to match.
- `docs/context/BRIEF.md`, `DESIGN.md` (fonts), `CONTENT_MODEL.md` (event date, no manual
  picks, social fields), `HOMEPAGE.md` (Instagram card, footer socials), `OLD_SITE.md` (URL map)
  — only where they now disagree with the decisions.
- `prompts/PROGRESS.md`: mark 01 done.

Suggested commits: `Record decisions from maintainer`, `Update content model for event dates`,
`Set fonts to Roboto Slab and Roboto`, `Update URL map with confirmed addresses`, `Update progress`.

Still unknown (leave as TODO, don't invent): photos, stickers, SVG logos, WordPress export,
newsletter link. List any new open questions at the end. Don't push.
