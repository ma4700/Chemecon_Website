# Progress

The agent updates this at the end of each session (and includes it in its last commit).

| # | Prompt | Status | Commits | Notes |
|---|---|---|---|---|
| 00 | Hello world (pipeline check) | done | c26c418..13c0f71 | Not yet deployed or tried in Pages CMS; needs a push and Pages source set to GitHub Actions. |
| 01 | Plan | done | 0a4c14e | |
| 01b | Decisions | done | e5b8249..145ad71 | Decisions 1–16 in docs/PLAN.md section 7. |
| 02 | Extend scaffold | done | 482315e..41c7116 | Header, menu and footer read data/site.yml and data/menu.yml (unstyled until 03). Check nested submenus in Pages CMS. |
| 03 | Design system | done | 1ac803f..f77c57c | Tokens, fonts, header/menu/footer, 12 section partials, style guide (hugo server -D → /styleguide/). Taste gate OPEN (see session summary). Two-card auto-fill comes with actions in 04. |
| 04 | Content types | done | fd59240..7f3020e | Actions + categories, ChemExpo editions, team, supporters; all menu pages and the homepage from sections; 404. Samples marked `sample: true` (prompt 06 replaces them). TODOs: partner form URL, ChemExpo 2026 title, real photos. |
| 05 | Pages CMS | done | 95f2723..dc64b8b | Media library, one `sections` page builder (17 blocks), pages, actions, categories, ChemExpo, team, supporters, settings + menu, all in Greek. Cross-checked against content, archetypes and partials. Not yet tried in the Pages CMS web app: see the session summary for the steps. |
| 06 | Migrate WordPress | done | acc6337..07e80ad | 109 actions, 174 people, 240 supporters, from tools/wp-import. Open: consent for names and photos before pushing; 6 posts left out for personal e-mails; about 35 older actions exist only as cards on the old category pages; 3 sample actions kept because nothing replaces them. |
| 07 | Integrations, SEO, a11y | done | 38ae132..9fc146f | Links all resolve; SEO head, favicons, robots.txt, Organization data; a11y, speed, impeccable audit/critique and editor stress tests fixed (session summary). Open: which sponsors to feature (homepage slider was removed in the CMS on 14 Dec), partner form + newsletter URLs, two job-post files still on the old WordPress server, ChemExpo 2026 title. |
| 08 | Guides | done | 6ed9c0b..46ff294 | Reference notes: docs/guide/EDITOR_NOTES.md (Greek), docs/MAINTAINING.md, short README. Open: write up the Pages deploy queue incident (no record in the repo); items marked «(να ελεγχθεί)» to confirm in the CMS; SVG uploads break the build. 1cc66ec also carries the rewritten prompt 08. |
| — | CMS interface in English | done | 3e60d89..1a0b9ce | Pages CMS labels, help text and option labels in English; field names, stored values and content unchanged (built site identical). EDITOR_NOTES.md, MAINTAINING.md and README re-checked against the code. Open: the per-topic guides in docs/guide/ still use the old Greek CMS names; help text for Slogan/Tagline ("will be used soon") and Featured ("homepage strip") no longer matches the templates. |
| — | Rich-text snippets, image options | done | 907f25f..3770816 | Seven "/" snippets in every rich-text field (photo layouts, button, note box), kept as HTML (hugo.toml `unsafe = true`), finished by layouts/partials/rich-text.html, styled in rich-text.css. Text photos are now resized (they were never published before: uploads live in assets/). Size/Shape/Focus on Text + image and Timeline photos, Focus only on Hero, Two cards, Photo gallery, Video poster; empty = as before (built site identical). Tested in the style guide at 390px and 1280px. Open: try each snippet once in the Pages CMS app (insert, add photo, save) to confirm the saved HTML matches what the templates expect. |
| 09 | Pre-launch review | todo | | |

## Fix-up prompt (reuse any time)
> Read CLAUDE.md and prompts/PROGRESS.md. In the last session you made commits X..Y.
> Problems I found: 1) … 2) … Fix each as its own small commit. Don't touch anything else.
