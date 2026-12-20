# Build plan — Chemecon website

Status: agreed. Written in prompt 01, updated with the maintainer's decisions in prompt 01b
(section 7).
Sources: `CLAUDE.md`, `docs/context/*.md`, the homepage sketch, the taste skill (2.5.1).

## 1. Summary

We are building a new static website for **Chemecon**, the volunteer association of chemical
engineering students at NTUA ("Chemical Engineers Connected", "we have good chemistry"). It
replaces a WordPress/Elementor site. It has to do four things, in this order: get students to join
as members and volunteers, show companies what Chemecon and ChemExpo reach so they become
sponsors, show the sponsors' logos as a thank-you, and keep "what's happening now" current. The
site is in Greek only (English brand terms kept). It is built with Hugo and our own templates,
hosted on GitHub Pages under `/Chemecon_Website/` for now and at the root of chemecon.org later,
with no trackers or cookies. Non-programmer volunteers who change every year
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
    seminars/  visits/  networking-events/  chemdays/  podcast/  articles/  opportunities/  (+ any category editors add)
/actions/<slug>/           one action / post
/chemexpo/                 ChemExpo: what it is + every edition, newest first
/chemexpo/<year>/          one edition (theme, date, venue, participants, gallery, link to its site)
/team/                     Η ομάδα: current team by group, alumni by year
/supporters/               Υποστηρικτές: all sponsors grouped, "become a partner" call
/contact/                  Επικοινωνία
/join/                     Join us: membership, benefits, link to the Google Form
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
| old post URLs (read from the REST API in prompt 06) | `/actions/<slug>/` | `aliases` written by the import script (prompt 06) |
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
(optional), `categories`\* (one key from the categories collection; Hugo reads a taxonomy from its plural key), `cover` + `cover_alt`\*,
`summary`\*, body (rich text), `gallery` (images, each with alt), `external_link` (optional, for
example a registration form).

### Action category (`content/categories/<slug>/_index.md`)
`title`\* (Greek label, e.g. Σεμινάρια), `tile_image` + `alt`, `description`, `weight` (order of
the tiles).

### Team member (`content/team/<slug>.md`, no page of its own)
`name`\*, `role`\*, `group`\* (select: General Coordinators, Coordinators, Marketing – Design,
Marketing – Social Media, Marketing – IT, Marketing – Videography, Actions, Operations,
Fundraising), `photo` + `photo_alt`, `year`\* (academic year, e.g. 2026-27), `alumni` (bool),
`weight` (order inside a group).

### Sponsor (`content/supporters/<slug>.md`, no page of its own)
`name`\*, `logo`\* (alt is generated from the name), `website`, `group`\* (select: Υποστηρικτές,
Συνεργάτες, Printed Materials, Product Sponsors, Φορείς, Οργανισμοί, Χορηγοί Εμπειρίας, Χορηγοί
Επικοινωνίας), `featured` (bool, homepage slider), `active` (bool; inactive ones go to a "past
supporters" list), `weight`.

### ChemExpo edition (`content/chemexpo/<year>.md` → `/chemexpo/<year>/`)
`year`\*, `title`\* (theme), `date` (first day; while it is in the future the edition counts as
upcoming on the homepage), `date_end`, `venue`, `participants` (text, e.g. "500+"), `logo` + alt,
`cover` + alt, `gallery`, `external_url`, body (rich text, optional).

### Site-wide data
- `data/site.yml`: name, tagline, slogan, email (used as a `mailto:` link; there is no contact
  form), one URL field per social network (instagram, facebook, twitter, linkedin, youtube,
  spotify; only instagram is filled at launch, empty ones are not shown), newsletter URL (TODO),
  join form URL, become-partner form URL, footer text, sign-off (#Keep_Reacting).
- `i18n/el.yaml`: every fixed interface string the templates print ("Διαβάστε περισσότερα",
  "Προηγούμενη σελίδα"…), so an English version could be added later without touching templates.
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
   themselves and nobody has to remember to untick a box. On the homepage, "Τι τρέχει τώρα;" keeps
   its hand-edited cards (with only one card entered, the second slot fills itself from the next
   upcoming item) and lists the other upcoming items under them (section 5). A ChemExpo edition whose date
   is in the future also counts as upcoming.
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
| 8 | Action list | title, source (latest / upcoming / past / one category), count, "see all" link | cards / compact list | renamed from "Cards"; hand-picked option dropped |
| 9 | Sponsors | title, group(s), featured only | slider / grid | — |
| 10 | Call-to-action band | title, text, button label + link, second button | — | + optional second button (Join / Become partner) |
| 11 | Video | YouTube/Vimeo URL\*, title, poster image + alt | — | click-to-load; caption replaced by a title (taste rule: no captions under pictures) |
| 12 | FAQ | title, items: question, answer | — | native `<details>`, no JS |
| 13 | Timeline | title, items: year, title, text, image + alt | — | — |
| 14 | Counters | items: number, label | — | renders only if at least one number is filled (old site showed zeros) |
| 15 | **Team** | title, show current / alumni | — | **new**: grouped from the team collection |
| 16 | **ChemExpo editions** | title, count | — | **new**: cards from the editions collection |
| 17 | **Contact details** | title, text | — | **new**: email as a `mailto:` link and the filled-in social links, from `data/site.yml` |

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
   image and button. If editors enter only one card, the second slot fills itself from the next
   upcoming item (the earliest future event date among actions and ChemExpo editions); if there is
   none, it is hidden. (Decided by the number of cards: Pages CMS won't save an empty list item.) Under the two cards, a compact list of the other upcoming items (the one shown in
   the card is left out; hidden when there are none). Editable: every field of both cards; this is
   the section the guide teaches first.
5. "We have good chemistry": horizontal photo strip from actions (scroll-snap, no autoplay).
   Editable: images + alt.
6. Sponsors: CSS marquee of featured logos, pauses on hover/focus, static grid under reduced motion.
   Editable: the `featured` box on each sponsor.
Footer (from `data/site.yml`): email (mailto), social icons for the networks that have a URL
(Instagram only at launch), newsletter link (hidden until the URL exists), Join us / Become a
partner links, #Keep_Reacting, a copyright line. No privacy link.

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
newest first, each with photo, name and role (as on the old site), smaller cards in collapsible year
blocks (`<details>`, newest year open) so ~120 people stay manageable. Every person is one entry in
the members collection, so removing someone is one delete. Editable: the members collection; the
page text.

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
- **Type.** Headings in **Roboto Slab** (slab like the logo), body in **Roboto**. Both open licence,
  self-hosted woff2 with Greek + Latin subsets only. (The old site's Poppins has no Greek glyphs.)
  Prompt 03 checks the Greek coverage of the actual files. One heading scale,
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

## 7. Decisions (maintainer, prompt 01b)

1. **Language:** Greek only; no multilingual config. Interface strings live in `i18n/el.yaml`
   so English could be added later.
2. **Editor language:** the CMS interface (labels, help text, section and option names) is
   **English**; site content stays **Greek**, and so does the editor guide. Changed from Greek
   CMS labels on 2026-12-20. Only labels changed: field names and stored values did not.
3. **Contact:** a `mailto:info@chemecon.org` link (address in `data/site.yml`). No form, no form service.
4. **Fonts:** Roboto Slab (headings), Roboto (body), self-hosted woff2, Greek + Latin subsets.
5. **Addresses:** `/join/`, `/team/`, `/supporters/`, `/about/faq/`, `/actions/podcast/`,
   `/chemexpo/<year>/` confirmed; old paths redirect via Hugo `aliases`.
6. **Team page:** as on the old site: current members by team with photos; alumni by year with
   photo, name and role. One entry per person, so removing someone is easy.
7. **Instagram card:** editor-uploaded images + "Follow @chemecon_ntua" link; no embed.
8. **Action lists:** latest, upcoming and by category; no hand-picked option. "Two cards"
   highlights specific things.
9. **Privacy page:** none for now; no `/privacy/` page or link.
10. **Social links:** Instagram only (`instagram.com/chemecon_ntua`). The other networks are empty
    fields in `data/site.yml`; only filled ones are shown.
11. **Supporters menu:** one `/supporters/` page; the three menu items jump to anchors on it; the
    other five groups appear on the page only.
12. **Event date** replaces the "upcoming" checkbox. Future dates show under "Τι τρέχει τώρα;" and
    in upcoming lists; past ones move to past lists on the daily rebuild.
13. **Domain:** final site at the root of chemecon.org; until then GitHub Pages under
    `/Chemecon_Website/`. All links work in both.

14. **"Τι τρέχει τώρα;" card:** the cards stay hand-edited. With only one card entered, the second
    slot fills itself from the next upcoming item (earliest future event date); with none, it is hidden. The upcoming list
    underneath leaves out the item shown in the card.
15. **Old content source:** no WordPress export. Actions come from the old site's public REST API
    (prompt 06). Team and alumni (name, role, team, year, photo) come only from the public page
    https://chemecon.org/about/team/; a missing photo gets the hexagon placeholder.
16. **ChemExpo editions** appear only on `/chemexpo/`; the ChemExpo tile on `/actions/` links there.
    An edition with a future date counts as upcoming for the homepage card and list.
17. **Old posts** (prompt 06): all are imported as actions, with two new categories, Άρθρα
    (`articles`) and Ευκαιρίες (`opportunities`: job ads, other organisations' events). Old pages
    about one action are imported too. Posts with people's personal e-mails are left out.
18. **Supporters** are imported from the public page https://chemecon.org/partners/.

Still to come from the team (TODO, nothing invented): photos, stickers, SVG logos, the newsletter
link.

### Technical decisions from prompt 03
- **Sections** are stored in front matter as `sections:`, each item with `type: <name>`
  (Pages CMS block field with `blockKey: type`); `type` picks `layouts/partials/sections/<name>.html`.
- **Uploads** live in `assets/uploads/` so Hugo can resize them. Pages CMS saves paths like
  `/uploads/photo.jpg` (media `input: assets/uploads`, `output: /uploads`); `partials/image.html`
  reads them from `assets/`. Placeholders are in `assets/uploads/placeholders/` until real photos arrive.
- **Images** are served as WebP in several widths with `srcset`; the hero also gets a 4:5 crop for phones.
- **FAQ answers are shown in full** (no accordion), so they read and search easily.
- **Style guide** at `/styleguide/` is a draft page: visible only with `hugo server -D`.
- **CSS** is bundled by `css.Build` from `assets/css/main.css`; JS by `js.Build` from `assets/js/main.js`.

### Technical decisions from prompt 04
- **Group lists in `data/`.** Team groups (`data/team.yml`) and supporter groups with their anchors
  (`data/supporters.yml`) set the order on the pages; the CMS select fields must list the same names.
- **Team members and supporters have no feed** (`outputs: [html]`), so a removed person's name doesn't
  linger in feed readers.
- **`buildFuture = true`**: a ChemExpo edition's `date` is its first day, and editors expect a saved
  entry to appear at once.
- **Named button links**: a button link `join-form`, `partner-form` or `newsletter` uses the address in
  `data/site.yml`; the button hides while it is empty. The join form URL comes from the old /members/ page.
- **Category tiles have no alt field**: the label sits right under the picture, so the image is decorative.
- **Members without a photo** show their initials on a plain panel.
- **The logo strip moves only when the logos overflow the screen**, with a pause button (WCAG 2.2.2).
- **Links in text** (`/join/`) get the base path through a render hook, so they work under the sub-folder.

### Technical decisions from prompt 05 (Pages CMS)
- **One `sections` block list** (component in `.pages.yml`, `blockKey: type`) used by every page;
  each block is named after its partial and lists exactly the fields that partial reads.
- **Pages are fixed file entries** under «Pages»; a new page also needs a menu link, so a developer adds it.
- **Category picker**: a reference field stores the category's `key` field (equal to its folder name),
  since Pages CMS can only store a value from the entry's fields or path.
- **File names**: actions ask the editor for a file name on creation (it becomes the URL; Greek titles
  don't make readable ones); ChemExpo uses the year; team and supporters use a timestamp (no URL).
- **Academic years use a plain hyphen** (2026-27); the template also accepts a dash and treats
  both as one year, and shows a dash.
- **Required only where the page can't do without**: page title; action title and date; ChemExpo
  year (the file name) and theme; member and supporter name; supporter group (otherwise shown
  nowhere); category key and title; site name; menu label and link. Everything else is optional,
  because every template skips or falls back when a field is empty. Section blocks have no required
  fields, so a deliberately empty card (the auto-filled "Τι τρέχει τώρα;" one) can be saved.
- **Alt text is optional**, with help text asking for it when an image is set; an empty alt falls
  back to the section, card, page or member title. No alt field for decorative images (value
  icons, video poster, category tiles) or logos (alt made from the name).
- **`settings.content.merge: true`** keeps developer keys the forms don't show (`aliases`,
  `cascade`, `outputs`, `build`, `sample`).

## 8. Commit plan, prompts 02–09

Each line is roughly one small commit; bigger ones split further when built.

**02 — Scaffold**
- Set Greek language and site title · Add Greek interface strings file (`i18n/el.yaml`)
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
- Add WordPress import script (public REST API) · Add import script readme
- Import actions from old site · Import images from old site (binary, own commit) ·
  import fixes, one per problem
- Add team page import (public `/about/team/` page) · Import team and alumni ·
  Import team photos (binary, own commit)
- Remove sample entries · Update progress

**07 — Polish**
- Add newsletter link (when the URL exists) · Add contact section with mailto link · Add seo and social metadata ·
  Add sitemap and robots · Add organisation structured data
- Accessibility fixes (one per issue) · Preload hero image · Optimise images and css
- taste-gate fixes · Update progress

**08 — Guides**
- Write editor guide (one commit per page: login, action, page, menu, images/alt text, footer,
  team, sponsors, deleting, "nothing changed", "I broke something", do's and don'ts)
- Write maintainer handover · Link guides from readme · Update progress

**09 — Review**
- Add pre-launch review (then stop)
