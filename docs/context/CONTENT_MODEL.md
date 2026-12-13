# Content model

> Status: DRAFT — confirm in prompt 01.
> Principle: developers build the frame (header, footer, menu, colours, fonts) and a
> **library of section types**. Editors build pages in Pages CMS by adding, reordering and
> filling sections — a simple page builder (`block` field with `list: true`, see pagescms.org docs).
> Editors never choose free colours or fonts; only the options each section allows.

## Section library (each = one Hugo partial + one CMS block + one guide page)
| Section | Fields | Options |
|---|---|---|
| Hero | image*, alt*, title*, subtitle, button label + link | overlay dark/none |
| Text | rich text* | width normal/wide |
| Text + image | title, rich text*, image*, alt* | image left/right |
| Values / icons | title, items: icon/image, title, short text | 2/3/4 columns |
| Category tiles | title, items: image, label, link | — |
| Two cards ("what's happening now") | two items: title, text, image, button label + link. If the second card is left empty it fills itself from the next upcoming item (earliest future event date of actions and ChemExpo editions), or is hidden when there is none; the upcoming list under the cards leaves that item out | — |
| Gallery | title, images (+alt) | grid / scrolling strip |
| Cards (list of actions/posts) | title, source: latest, upcoming, past or one category (no hand-picked items), count | — |
| Sponsors | title, group(s) to show, featured only (bool) | slider / grid |
| Call-to-action band | title, text, button label + link | — |
| Video | YouTube/Vimeo URL*, caption | click-to-load (no cookies until clicked) |
| FAQ | items: question, answer | — |
| Timeline | items: year, title, text, image | — |
| Counters | items: number, label | — |
Every section also has: background (white/cream/grey/lavender/navy/red), spacing (normal/compact).
Missing optional fields never break the layout.

## Content types
### Page (`content/` sections, e.g. `/about/`, `/contact/`)
title*, description (SEO), sections (list of blocks above), show_in_menu, menu parent, menu order.
Homepage = `content/_index.md`, same sections field.

### Action / post (`content/actions/` → `/actions/<slug>/`)
title*, date*, category* (Σεμινάρια, Επισκέψεις, Networking Events, ChemDays, ChemExpo, Podcast, other — editable list), cover image + alt*, summary*, body (rich text), gallery, event_date (optional; while it is in the future the action counts as upcoming and shows under "Τι τρέχει τώρα;", after it passes the action moves to past lists on the daily rebuild).
Category pages list actions newest first.

### Team member (`data/team/` or `content/team/`)
name*, role*, team (General Coordinators, Coordinators, Marketing › Design/Social Media/IT/Videography, Actions, Operations, Fundraising), photo + alt, academic year*, alumni (bool).
Team page groups current members by team; alumni by year. (~50 current, ~120 alumni entries.)
Photos and names are personal data: only with members' consent; easy to remove.

### Sponsor (`data/sponsors/` — one file per sponsor or one list)
name*, logo*, url, group* (Υποστηρικτές, Συνεργάτες, Printed Materials, Product Sponsors, Φορείς, Οργανισμοί, Χορηγοί Εμπειρίας, Χορηγοί Επικοινωνίας), featured (bool), active (bool / last year).
Supporters page groups by group; homepage slider shows featured ones.

### ChemExpo editions (`content/chemexpo/<year>/` or a list on one page)
year*, title/theme*, date (first day; a future date makes the edition count as upcoming for the homepage card and list), date_end, venue, participants, logo, photos, external site URL.

## Site-wide editable data
- `data/site.yml`: name, tagline, email (shown as a mailto link; no contact form), one URL field per social network (Instagram, Facebook, Twitter/X, LinkedIn, YouTube, Spotify; empty fields are not shown), newsletter URL, join (member) form URL, become-partner form URL, footer text.
- `data/menu.yml`: menu items (label, link, children), "Join us" button.

## Media
`assets/uploads/` (Hugo can resize) — Pages CMS `media.input`/`output` must match.

## URLs
Keep old paths where possible (see OLD_SITE.md); `aliases` for the rest.
