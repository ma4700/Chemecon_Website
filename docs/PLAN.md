# Build plan — Chemecon website

Status: DRAFT from prompt 01, waiting for the maintainer's answers to section 7.
Sources: `CLAUDE.md`, `docs/context/*.md`, the homepage sketch, the taste skill (2.5.1).

## 1. Summary

We are building a new static website for **Chemecon**, the volunteer association of chemical
engineering students at NTUA ("Chemical Engineers Connected", "we have good chemistry"). It
replaces a WordPress/Elementor site. It has to do four things, in this order: get students to join
as members and volunteers, show companies what Chemecon and ChemExpo reach so they become
sponsors, show the sponsors' logos as a thank-you, and keep "what's happening now" current. The
site is in Greek (English brand terms kept). It is built with Hugo and our own templates, hosted on
GitHub Pages for now, with no trackers or cookies. Non-programmer volunteers who change every year
edit it in Pages CMS: developers build the frame and a **library of sections**, and editors put
pages together from those sections, fill in actions, team members and sponsors, and never touch
code, Markdown or Git.

## 2. Sitemap and old → new URLs

```
/                          Αρχική (homepage, built from sections)
/about/                    Το Chemecon: vision, mission, goals, history timeline
/about/faq/                Συχνές ερωτήσεις (FAQ)
/actions/                  Δράσεις: category tiles + latest actions
/actions/<category>/       one page per category, newest actions first
    seminars/  visits/  networking-events/  chemdays/  podcast/  (+ any category editors add)
/actions/<slug>/           one action / post
/chemexpo/                 ChemExpo: what it is + every edition, newest first
/chemexpo/<year>/          one edition (theme, date, venue, participants, gallery, link to its site)
/team/                     Η ομάδα: current team by group, alumni by year
/supporters/               Υποστηρικτές: all sponsors grouped, "become a partner" call
/contact/                  Επικοινωνία
/join/                     Join us: membership, benefits, link to the Google Form
/privacy/                  Privacy notice (only if the maintainer gives the text, see Q9)
/404.html
/sitemap.xml, /robots.txt
```

The "Supporters" menu children (Συνεργάτες, Product Sponsors, Χορηγοί Επικοινωνίας) link to
anchors on `/supporters/` (`#partners`, `#product-sponsors`, `#communication-sponsors`), not to
separate pages: one page is easier to keep in order with 150+ logos.

| Old URL | New URL | How |
|---|---|---|
| `/` | `/` | same path |
| `/about/` | `/about/` | same path |
| `/about/` (FAQ part) | `/about/faq/` | new page; `/about/` links to it |
| `/members/`, `/members/#why` | `/join/` | `aliases` on `/join/` |
| `/about/team/` | `/team/` | `aliases` on `/team/` |
| `/actions/` | `/actions/` | same path |
| `/actions/seminars/`, `/actions/visits/`, `/actions/networking-events/`, `/actions/chemdays/` | same | category term pages keep the paths |
| `/podcast/` | `/actions/podcast/` | alias on the podcast category page |
| `/category/upcoming/` | `/actions/` | alias (upcoming actions are listed at the top) |
| `/chemexpo/` | `/chemexpo/` | same path |
| `/partners/` | `/supporters/` | alias |
| `/contact/` | `/contact/` | same path |
| old post URLs (unknown until the export arrives) | `/actions/<slug>/` | `aliases` written by the import script (prompt 06) |
| "test" page, comment feeds, `/feed/` | — | dropped |

Aliases are Hugo's HTML redirect pages, which work on GitHub Pages and on any server. On the org's
own server they can later become real 301s.

## 3. Content model (final, from CONTENT_MODEL.md)

CONTENT_MODEL.md is confirmed with the changes below. Prompt 04 updates that file to match.

### Pages (`content/<name>/_index.md` or `content/<name>.md`)
`title`\*, `description` (SEO, help text: one sentence, ≤ 155 characters), `sections` (list of
blocks from section 4), `menu` fields handled in `data/menu.yml` (see change 6). The homepage is
`content/_index.md` with the same fields.

### Action (`content/actions/<slug>.md` → `/actions/<slug>/`)
`title`\*, `date`\* (publish date), `event_date` (optional, when it happens), `event_end`
(optional), `category`\* (pick one from the categories collection), `cover` + `cover_alt`\*,
`summary`\*, body (rich text), `gallery` (images, each with alt), `external_link` (optional, for
example a registration form).

### Action category (`content/categories/<slug>/_index.md`)
`title`\* (Greek label, e.g. Σεμινάρια), `tile_image` + `alt`, `description`, `weight` (order of
the tiles).

### Team member (`content/team/<slug>.md`, no page of its own)
`name`\*, `role`\*, `group`\* (select: General Coordinators, Coordinators, Marketing – Design,
Marketing – Social Media, Marketing – IT, Marketing – Videography, Actions, Operations,
Fundraising), `photo` + `photo_alt`, `year`\* (academic year, e.g. 2026–27), `alumni` (bool),
`weight` (order inside a group).

### Sponsor (`content/supporters/<slug>.md`, no page of its own)
`name`\*, `logo`\* (alt is generated from the name), `url`, `group`\* (select: Υποστηρικτές,
Συνεργάτες, Printed Materials, Product Sponsors, Φορείς, Οργανισμοί, Χορηγοί Εμπειρίας, Χορηγοί
Επικοινωνίας), `featured` (bool, homepage slider), `active` (bool; inactive ones go to a "past
supporters" list), `weight`.

### ChemExpo edition (`content/chemexpo/<year>.md` → `/chemexpo/<year>/`)
`year`\*, `title`\* (theme), `date`, `venue`, `participants` (text, e.g. "500+"), `logo` + alt,
`cover` + alt, `gallery`, `external_url`, body (rich text, optional).

### Site-wide data
- `data/site.yml`: name, tagline, slogan, email, social links (each: platform, URL; empty = hidden),
  newsletter URL, join form URL, become-partner form URL, footer text, sign-off (#Keep_Reacting).
- `data/menu.yml`: items (label, link, children), the "Join us" button (label, link).

### Changes to CONTENT_MODEL.md and why
1. **Team members and sponsors are one Markdown file each in `content/`, not entries in `data/`.**
   Pages CMS handles one-file-per-item collections well (list, search, delete one person), and
   removing a person on request becomes "delete one entry", which matters for consent. They are
   "headless" (Hugo `build: render: never`), so no page is created per person or sponsor.
2. **Categories become their own small collection** (a Hugo taxonomy whose term pages are served
   at `/actions/<category>/`). Editors can add a category, and its tile image, label and order on
   the homepage and `/actions/` come from it. Actions pick a category from that list, so
   spelling can't drift.
3. **`upcoming` (bool) is replaced by `event_date`.** An action is "upcoming" while its event date
   is in the future. The site rebuilds every night (prompt 02), so finished events drop off by
   themselves and nobody has to remember to untick a box. (The homepage card "Τι τρέχει τώρα" is
   still edited by hand; see section 5.)
4. **ChemExpo editions get their own pages** (`/chemexpo/<year>/`), because each has a gallery and a
   history worth keeping. `/chemexpo/` lists them. The "ChemExpo" category tile links to
   `/chemexpo/`.
5. **Podcast becomes an action category** (`/actions/podcast/`), with an alias from `/podcast/`.
   Episodes are actions with a Spotify/YouTube link.
6. **Menu lives only in `data/menu.yml`.** Per-page `show_in_menu` / `menu parent` / `menu order` is
   dropped: two places for one menu confuse editors. The menu file is one ordered list in the CMS.
7. **Sponsor logo alt text is generated** ("Λογότυπο {name}") instead of being required, because
   150 sponsors × a typed alt adds friction and nothing else for logos. Every other image keeps a
   required alt field.
8. **Uploads go in `assets/uploads/`** so Hugo can resize them (Pages CMS media input/output set to
   match in prompt 05).

## 4. Section library

Each section is one partial in `layouts/partials/sections/`, one block in `.pages.yml` and one
page in `docs/guide/`. Every section has **background** (white / cream / grey / lavender / navy /
red; text and link colours switch automatically) and **spacing** (normal / compact). A section
with nothing filled in renders nothing.

| # | Section | Fields | Options | Change vs draft |
|---|---|---|---|---|
| 1 | Hero | image\*, alt\*, title\*, subtitle, button label + link | overlay dark/none; height full/half | + height option (inner pages need a shorter hero) |
| 2 | Text | rich text\*, title | width normal/wide | + optional title |
| 3 | Text + image | title, rich text\*, image\*, alt\* | image left/right | — |
| 4 | Values / icons | title, intro, items: icon/image + alt, title, short text | 2/3/4 columns | + intro |
| 5 | Category tiles | title; items come from the categories collection | show all / pick | **automatic** from categories instead of typed items |
| 6 | Two cards | two items: title, text, images (1–4) + alt, button label + link | — | + up to 4 images, so the Instagram card can show a few posts |
| 7 | Gallery | title, images + alt | grid / scrolling strip | — |
| 8 | Action list | title, source (latest / upcoming / one category), count, "see all" link | cards / compact list | renamed from "Cards"; manual picks dropped (see Q8) |
| 9 | Sponsors | title, group(s), featured only | slider / grid | — |
| 10 | Call-to-action band | title, text, button label + link, second button | — | + optional second button (Join / Become partner) |
| 11 | Video | YouTube/Vimeo URL\*, title, poster image + alt | — | click-to-load; caption replaced by a title (taste rule: no captions under pictures) |
| 12 | FAQ | title, items: question, answer | — | native `<details>`, no JS |
| 13 | Timeline | title, items: year, title, text, image + alt | — | — |
| 14 | Counters | items: number, label | — | renders only if at least one number is filled (old site showed zeros) |
| 15 | **Team** | title, show current / alumni | — | **new**: grouped from the team collection |
| 16 | **ChemExpo editions** | title, count | — | **new**: cards from the editions collection |
| 17 | **Contact details** | title, text | — | **new**: email, socials, form/mailto from `data/site.yml` |

Pages and their sections (default content; editors can reorder, add or remove):

| Page | Sections |
|---|---|
| Home (per HOMEPAGE.md) | Hero (team photo, "Chemecon, we have good chemistry") → Values/icons "Chemical Engineers Connected" (the 4 old value points) → Category tiles "Δράσεις" → Two cards "Τι τρέχει τώρα;" (Instagram · next big thing) → Gallery strip "We have good chemistry" → Sponsors slider (featured) |
| About | Hero (half) → Text (vision & mission) → Values/icons (goals) → Timeline (2013–2026) → CTA band (FAQ link + Join us) |
| FAQ | Text (intro, short) → FAQ → CTA band (contact) |
| Actions | template: Action list (upcoming, if any) → Category tiles → Action list (latest 9); the page's own `sections` add an optional intro on top |
| Action category | template: category title + description → all actions in it, newest first, paginated |
| Team | Hero (half, team photo) → Text (how the team works) → Team (current) → Team (alumni) → CTA band (become a volunteer) |
| ChemExpo | Hero (half) → Text + image (what ChemExpo is) → Counters (participants, editions) → ChemExpo editions → Sponsors (grid, ChemExpo groups) → CTA band (become a partner) |
| Supporters | Text (thank-you intro) → Sponsors (grid, one per group, anchored) → CTA band (become a partner, Google Form) |
| Contact | Contact details → FAQ (optional, short) |
| Join | Hero (half) → Values/icons (member benefits) → Text (€10 for 5 years, how to join) → CTA band (Google Form) → FAQ (optional) |

## 5. Page layout notes

**Home.** Header: logo left, menu, red "Join us" button (all from `data/menu.yml`). Then the six
sections above, in that order, each an editable block in `content/_index.md`:
1. Hero: full-viewport team photo with a dark overlay, headline + one line + one button (Join us).
   Editable: photo, alt, headline, subtitle, button. Enters once on load (fade/rise, off with
   reduced motion).
2. "Chemical Engineers Connected": short intro and 4 goals as icon + title + one line, 4 columns
   (2 on a tablet, 1 on a phone). Hexagon mark as the icon frame. Editable: everything.
3. Δράσεις: category tiles as rounded shapes with photo + label (the sketch's ~6 bubbles), links to
   `/actions/<category>/`. Editable: through the categories collection (image, label, order).
4. Τι τρέχει τώρα;: two cards side by side (stacked on a phone). Left: "Instagram", 3–4 uploaded
   images + "Follow @chemecon_ntua". Right: the next big thing, e.g. "Coming soon: ChemExpo" with
   image and button. Editable: every field of both cards; this is the section the guide teaches first.
5. "We have good chemistry": horizontal photo strip from actions (scroll-snap, no autoplay).
   Editable: images + alt.
6. Sponsors: CSS marquee of featured logos, pauses on hover/focus, static grid under reduced motion.
   Editable: the `featured` box on each sponsor.
Footer (from `data/site.yml`): email, social icons, newsletter link, Join us / Become a partner
links, #Keep_Reacting, legal line.

**Generic page** (About, FAQ, Join, Contact…): header → optional Hero (half) → the page's sections
in order → footer. Title and description are always editable; if there's no Hero, a plain title
band is rendered from `title`, so a page never starts headless.

**Actions list** (`/actions/`): title band → "Coming up" list (only if any `event_date` is in the
future) → category tiles → latest actions as cards (cover, category tag, date, title, summary),
newest first, paginated at 12. Editable: actions, categories, an optional intro.

**An action** (`/actions/<slug>/`): cover image (wide, cropped by Hugo) → category tag + date (and
event date if set) → title → summary as the lead → body → gallery (if any) → external link button
(if any) → "More in <category>" (3 cards). Every part except title, date, category, cover and
summary is optional and disappears when empty.

**Team** (`/team/`): half hero → short text → current members grouped (General Coordinators
first, then the others, in the group order of the select field), each a card with photo (or a
hexagon placeholder with initials if there's no photo), name, role → alumni grouped by academic year,
newest first, names and roles only, in collapsible year blocks (`<details>`) so ~120 names stay
short. Editable: the members collection; the page text.

**Supporters** (`/supporters/`): intro → one block per group (heading with anchor, logo grid, logos
greyscale-free, links open the sponsor's site when a URL exists) → "past supporters" per group
collapsed → CTA band with the become-partner form. Editable: sponsors collection, group order (in
the section), intro, CTA.

## 6. Design direction

The taste skill classes this as a **service**-kind site (people join and partner with it):
photographs lead, flat colour grounds, type and the hover layer; no shaders, scenes, effect grounds
or card loops. Adapted to our palette, fonts and the page-builder model:

- **Palette by role, not by taste.** White and cream are the main grounds, navy the one strong
  band per page (the taste "dark-band" rhythm) and the footer, red for buttons, links and the Join us
  button only. Lavender is a soft secondary ground and tag colour. (The skill bans violet/lavender;
  DESIGN.md overrides this, and we keep lavender to grounds and tags, never accents or gradients.)
- **Type.** Headings in **Roboto Slab** (open licence, Greek + Latin, slab like the logo); body in
  **Commissioner** (open licence, designed by a Greek type designer, full Greek). Both
  self-hosted woff2, Greek + Latin subsets only. Fallback pair if Q4 picks differently: Noto Serif
  Display / Noto Sans. To confirm Greek coverage of the actual files in prompt 03. One heading scale,
  clamp()-based, big on the hero ("Chemecon, we have good chemistry" set large is the homepage's
  type moment).
- **Photographs carry every section** where they exist: the hero is the team photo, the tiles and
  the strip are action photos. No stock photos (DESIGN.md overrides the skill's stand-in photos).
  Until real photos arrive we use flat coloured blocks with the hexagon mark, never fake people.
- **Equal edges, one container.** One `.wrap` width (about 1200px) for every section; full-bleed
  only for the hero, gallery strip and sponsor marquee.
- **Generous, consistent section rhythm** instead of the skill's strict "one section = one screen":
  editors fill sections with any amount of content, so heights follow content, with large fixed
  vertical padding. The homepage hero alone fills the first screen. The gate's section-height checks
  will be waived with that reason.
- **Chemistry motif used sparingly:** the hexagon mark as icon frames, list bullets and the team
  photo placeholder; one large outline hexagon behind a heading at most per page. Easter-egg
  stickers (when the files arrive) on the 404 page, the footer corner and on hover over the logo.
- **Shapes:** soft radius (8–16px) on cards and tiles, fully rounded category bubbles as in the
  sketch; one card style site-wide; one button pair (solid red, outline navy) that steps on hover
  and presses on click.
- **Motion is quiet:** the hero enters once, cards lift 2px and photos zoom 1.02 on hover,
  underlines draw, the sponsor marquee; one "dealt moment" per long page, photo- or type-led (e.g.
  the timeline's years revealing as text). Nothing fades in on scroll; everything stops under
  `prefers-reduced-motion`.
- **Accessibility as a design input:** only the contrast pairs in DESIGN.md; visible red/navy
  focus ring with a white offset; 44px tap targets; `lang="el"`.
- **The skill's checks run on Hugo's output** (`public/`), not on its starter kit: we keep our own
  CSS (tokens, one file per component) rather than copying `system.css`, and use the skill's scripts
  (copy-lint, consistency, check, perf, gate) as the finish gate.

## 7. Open questions for the maintainer

1. **Second language:** Greek only at launch, or Greek + English? If English, is it the whole site
   or a few key pages (home, about, ChemExpo, supporters)? This must be decided before prompt 02.
2. **Editor language:** should the CMS labels, help text and editor guide be in Greek? (I'll assume
   Greek unless you say otherwise.)
3. **Contact:** a plain `mailto:info@chemecon.org` button, or a form? If a form, which service
   (e.g. Formspree, Web3Forms, Basin)? Each sends visitor data to a third party, which means a line
   in the privacy notice.
4. **Fonts:** has the design team named the logo font? If not, are Roboto Slab (headings) +
   Commissioner (body) acceptable?
5. **URLs I chose; please confirm:** `/join/` (from `/members/`), `/team/` (from `/about/team/`),
   `/supporters/` (from `/partners/`), `/about/faq/` as its own page, `/actions/podcast/` (from
   `/podcast/`), `/chemexpo/<year>/` pages. Or would you rather keep old paths exactly
   (`/members/`, `/about/team/`, `/partners/`, `/podcast/`)?
6. **Team member data:** are photos and names of current members published only with consent? Is
   there a consent record? For the ~120 alumni, names only, or not at all?
7. **Instagram card:** OK as editor-uploaded images + a "Follow" link (no embed), as HOMEPAGE.md
   suggests?
8. **Action list section:** OK to drop "manual picks" (lists are by latest / upcoming / category
   only)? It keeps the CMS simpler. The "Two cards" section covers hand-picked highlights.
9. **Privacy notice:** do you want a `/privacy/` page? I won't write legal text; if yes, who
   provides it? (Recommended: the site sets no cookies, but the contact method, team photos and
   Google Forms links are worth a short notice.)
10. **Twitter/X:** keep the link or drop it? And the YouTube, Spotify and newsletter URLs, when
    you have them.
11. **Supporters menu:** is linking "Συνεργάτες / Product Sponsors / Χορηγοί Επικοινωνίας" to
    anchors on one `/supporters/` page fine? What happens to the other five groups: shown on the page
    but not in the menu?
12. **Upcoming:** OK to replace the "upcoming" checkbox with an event date, as in section 3,
    change 3?
13. **Domain:** will the final site live at `chemecon.org` (root)? This affects canonical URLs and
    when we switch the old WordPress off.
14. **Uncommitted context files:** `CLAUDE.md`, `docs/context/*`, two prompts, `.gitignore`, the new
    `HOMEPAGE.md` and the logo/palette/sketch images are changed but not committed. Should I commit
    them (the images as a separate commit), or will you?

## 8. Commit plan, prompts 02–09

Each line is roughly one small commit; bigger ones split further when built.

**02 — Scaffold**
- Set site language and title (+ `Add English language config` only if Q1 says bilingual)
- Add site settings data file · Add menu data file
- Read site name from site settings · Render menu from menu data
- Expose site settings and menu in Pages CMS
- Add nightly rebuild to deploy workflow
- Add developer readme · Update progress

**03 — Design system**
- Add design tokens · Add base styles and reset · Add self-hosted fonts (binary, own commit) ·
  Add font-face rules · Bundle CSS with Hugo Pipes
- Add skip link and header markup · Style the header · Add mobile menu toggle ·
  Add footer markup · Style the footer · Add logo files (binary)
- Add section wrapper with background and spacing · then one commit per section partial
  (hero, text, text-image, values, two cards, gallery, CTA band, video, FAQ, timeline, counters,
  contact details); the collection-driven ones (tiles, action list, sponsors, team, editions) come in 04
- Add styleguide page · taste-gate fixes, one per finding · Update progress

**04 — Content types**
- Add image partial with srcset · Add uploads folder
- Add categories taxonomy and category pages · Add action archetype · Add action list template ·
  Add action page template · Add sample actions · Add category tiles section · Add action list section
- Add team member archetype · Add team section · Add team page and sample members
- Add sponsor archetype · Add sponsors section with slider · Add supporters page and sample sponsors
- Add ChemExpo edition archetype and templates · Add editions section · Add sample editions
- Add page archetype · Build homepage from editable sections · Add about, join, contact, FAQ pages
- Add 404 page · Record upload folder in plan · Update progress

**05 — Pages CMS**
- Set media folder in Pages CMS · one commit per collection (pages, actions, categories, team,
  supporters, ChemExpo) · Add section blocks to Pages CMS (split by group) · Add homepage file entry
- Add cms field reference (`docs/guide/`) · Update progress

**06 — Migrate**
- Add wordpress import script · Add import script readme
- Import pages from old site · Import actions · Import ChemExpo editions · Import sponsors ·
  Import media library (binary, own commits) · import fixes, one per problem
- Remove sample entries · Update progress

**07 — Polish**
- Add newsletter signup · Add contact section (per Q3) · Add seo and social metadata ·
  Add sitemap and robots · Add organisation structured data
- Accessibility fixes (one per issue) · Preload hero image · Optimise images and css
- Add privacy page placeholder (if Q9) · taste-gate fixes · Update progress

**08 — Guides**
- Write editor guide (one commit per page: login, action, page, menu, images/alt text, footer,
  team, sponsors, deleting, "nothing changed", "I broke something", do's and don'ts)
- Write maintainer handover · Link guides from readme · Update progress

**09 — Review**
- Add pre-launch review (then stop)
