# Import from the old WordPress site

Scripts that copied chemecon.org (WordPress) into this site in December 2026. They are kept so
anyone can see how the content got here; the site itself doesn't need them.

They use only the old site's public pages: the REST endpoints `posts`, `pages`, `categories` and
`media`, plus `/about/team/` and `/partners/`. They never read `/users` or `/comments`, and the
author of a post is dropped.

## How to run

You need Python 3. Run from the repository root, in this order:

    python tools/wp-import/download.py          # saves raw files in docs/context/assets/old-site/
    python tools/wp-import/import_actions.py    # posts and old action pages -> content/actions/
    pip install pillow                          # the next two resize pictures with it
    python tools/wp-import/import_team.py       # /about/team/ -> content/team/
    python tools/wp-import/import_supporters.py # /partners/ -> content/supporters/

The raw files are git-ignored. Never commit them.

**Re-running overwrites imported files**, including changes editors made to them in Pages CMS. The
scripts touch only files marked `imported: "wordpress"`. Images already downloaded are kept.

## What the actions script decides

- All old posts had one WordPress category, so the new category is set by post id, at the top of
  `import_actions.py`.
- Posts with personal e-mail addresses are skipped. They are listed in `SKIP_POSTS`, with the reason.
- The first picture becomes the cover, the rest the gallery. Old pictures without alt text get the
  action's title.
- Every imported action has its old address in `aliases`, so old links still work.

## What the team script decides

- The current members' names were drawn inside their pictures, so they were typed by hand into
  `docs/context/assets/old-site/team-cards.json` (git-ignored, the script explains the format).
  Only the photo part of each picture is kept.
- The old page grouped alumni by one year. "2026" became the academic year 2025-26, and so on.
- Roles that match no team (HR, PR, Podcast, Newsletter) are kept as text, without a group.

## What the supporters script decides

- A company shown in two groups on the old page has one file in each.
- Names missing from the old page were read from the logos. One logo nobody could name is skipped.
- Nobody is marked as featured: the team chooses.
