# Content model

> Status: DRAFT proposal — confirm against the old site inventory before prompt 04.
> Rule: each type = one folder in `content/`, one archetype, one `.pages.yml` collection.

## Types

### Page (`content/pages/` → `/<slug>/`)
Generic pages: About, Contact, Join us, …
Fields: title*, description (SEO, ≤160 chars), hero image + alt, body, show_in_menu (bool), menu_order.

### News / post (`content/news/` → `/news/<slug>/`)
Fields: title*, date*, summary*, cover image + alt*, body*, tags, draft (bool).
List page paginated, newest first.

### Event (`content/events/` → `/events/<slug>/`)  ← only if the org runs events
Fields: title*, start*, end, location, registration_url, cover + alt, body.
Listing splits "upcoming" / "past" at build time (note: a static site only
re-sorts when it rebuilds — the deploy workflow runs on a daily schedule for this).

### Team member (`content/team/`) ← only if wanted
Fields: name*, role*, photo + alt, short bio, order.

## Site-wide editable data (`data/` + `.pages.yml` "file" entries)
- `data/site.yml`: org name, tagline, contact email, phone, address, social links, newsletter signup URL, donate URL
- `data/menu.yml`: main menu items (label, link), footer links
- `content/_index.md` front matter: homepage sections (hero text, CTA, featured items)

## Media
- Uploads go to `static/uploads/` or `assets/uploads/` (decide in prompt 04: `assets/` allows resizing; Pages CMS must point to the same folder).

## URLs
- Preserve old WordPress URLs where they had traffic; otherwise add Hugo `aliases` so old links redirect. List in `OLD_SITE.md`.
