# Prompt 00 — Hello world (prove the pipeline works)

Read `CLAUDE.md`. Ignore `docs/context/` for now. The only goal of this session is a
one-page "Hello world" site that builds, deploys to GitHub Pages, and can be edited in
Pages CMS. No design, no real content, no extra features.

Run `git pull` first. Check `hugo version` says `+extended`; tell me and stop if not.

Before writing config, read:
- Hugo's official GitHub Pages guide (gohugo.io → Host and deploy → GitHub Pages)
- pagescms.org/docs: Collections and files, File formats, and the Rich text field page

Make these commits, in order, each small, running `hugo --gc --minify` before each one:

1. `Add Hugo config and gitignore`
   `hugo.toml` with just `baseURL = "/"`, `title`, `languageCode`. `.gitignore` for
   `public/`, `resources/_gen/`, `.hugo_build.lock`, `.DS_Store`.
2. `Add minimal page layout`
   `layouts/_default/baseof.html` (plain HTML5, `<title>`, `<main>`), plus `index.html`,
   `single.html`, `list.html` that just print the title and content. No CSS yet.
3. `Add hello world homepage`
   `content/_index.md` with front matter `title: Hello world` and one sentence of body text.
4. `Add GitHub Pages deploy workflow`
   `.github/workflows/deploy.yml`, adapted from Hugo's official guide. Pin the Hugo
   version you have locally in one variable at the top. Pass the Pages base URL to
   `hugo --baseURL` so the site works at `https://<owner>.github.io/<repo>/`.
5. `Add Pages CMS config for the homepage`
   `.pages.yml` with a single `file` entry for `content/_index.md`, fields: `title`
   (string) and `body` (rich text). Make sure the rich-text field saves **Markdown**,
   not HTML (Hugo hides raw HTML by default) — check the rich-text docs for the option.
   No media config yet.

Then:
- Run `hugo server`, open it, confirm the page shows. Also test under a sub-path:
  `hugo server --baseURL http://localhost:1313/test/`.
- Add a row for prompt 00 to `prompts/PROGRESS.md` and commit it (`Update progress`).
- Don't push. End by listing the commits (hash + subject).
