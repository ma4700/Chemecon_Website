# Prompt 07 — Links, SEO, accessibility, speed and design review

Read `CLAUDE.md`, `docs/PLAN.md`, `docs/context/BRIEF.md`, `docs/context/DESIGN.md`,
`prompts/PROGRESS.md`. Run `git pull` first (editors may have changed content in the CMS).

> The items below are milestones, not single commits. Split each into small steps as
> described in CLAUDE.md (usually 5–60 lines per commit).

Decisions that apply (don't revisit): Greek only; contact is a `mailto:` link, no form;
no privacy page; only Instagram among social links for now (others are empty fields,
shown only when filled); no third-party scripts, embeds or cookies.

## 1. Links and integrations
- Newsletter: if `data/site.yml` has a newsletter URL, show a plain button/link in the
  footer (no embedded script). If empty, show nothing. Same for the Google Forms links
  (Join us, become a partner).
- Check every link and email on the site points to the right place. Report any TODOs left.

## 2. SEO and sharing
- Per-page title and description (from the page's `description`, else a sensible fallback),
  canonical URL, Open Graph + Twitter card tags, default share image (from the logo/brand
  assets), favicon set from `logo-badge-red-circle.png`.
- `sitemap.xml`, `robots.txt`, Organization structured data (name, logo, email, Instagram).
- `lang="el"` everywhere.

## 3. Accessibility
Keyboard-only walkthrough of every page type: skip link, visible focus, mobile menu,
heading order, landmarks, alt text, colour contrast per DESIGN.md (no red-on-navy text),
`prefers-reduced-motion` respected (sponsor slider, any animation).

## 4. Speed
Image sizes and `srcset` on every image, hero image preloaded and not lazy, fonts preloaded
with `font-display: swap`, no layout shift, CSS minified and fingerprinted. Report page
weight for the homepage and one action page.

## 5. Design review with impeccable
Follow the "Design skills" rules in CLAUDE.md (DESIGN.md wins; no init/document; no live mode).
1. Run `/impeccable audit` on home, an action page, the actions list, team, supporters,
   ChemExpo, contact and 404 — phone and desktop widths. Fix real issues.
2. Run `/impeccable critique` on the homepage and the team page. Fix only what fits
   DESIGN.md and HOMEPAGE.md; list the rest as suggestions for me instead of changing them.
3. `/impeccable polish` only on what the critique flagged and I'd likely accept
   (spacing, alignment, hierarchy). No new colours, fonts or layout changes.
Use the taste skill's finish gate only if impeccable's results look thin.

## 6. Editor-proofing
For each section type, make temporary content that tries to break it (empty optional fields,
very long title, huge image, missing image) and confirm the page still looks fine. Remove the
temporary content before committing.

Check: `hugo --gc --minify` with zero warnings. Update PROGRESS.md. Don't push.
End with: commits list, audit/critique findings fixed, suggestions you didn't apply, TODOs.
