# Old site inventory (chemecon.org, reviewed 2026-12-13)

- Platform: WordPress + Elementor on Plesk. Mostly Greek.
- WordPress export: **not yet provided.** When provided it is kept **local only** (`docs/context/assets/old-site/` is in `.gitignore`) because exports contain commenter/user emails and IPs.

## Pages today → new site (addresses confirmed by the maintainer in prompt 01b; old paths redirect via Hugo `aliases`)
| Old URL | What's there | New URL / plan |
|---|---|---|
| `/` | Hero "Chemical Engineers Connected", 4 value points, counters (showing 0), next action, team button, social, newsletter, useful links | `/` rebuilt per HOMEPAGE.md |
| `/about/` | Vision, mission, goals, history timeline 2013–2026, FAQ (~9 Q&A) | `/about/` (goals + timeline sections); FAQ moves to `/about/faq/` |
| `/members/` (+ `#why`) | Membership: €10 for 5 years, benefits, Google Form | `/join/` ("Join us"); alias `/members/` |
| `/about/team/` | Current team by role (~50) + alumni by year 2018–2026 (~120) | `/team/`; alias `/about/team/` |
| `/actions/` | Category index: Σεμινάρια, Επισκέψεις, Networking Events, ChemDays, older actions | `/actions/` + category pages |
| `/actions/seminars/`, `/actions/networking-events/`, `/actions/visits/`, `/actions/chemdays/` | category pages | keep same paths |
| `/chemexpo/` | ChemExpo 2023–2026 (date, venue, theme, 300–500+ participants, photo galleries, links to chemexpoYYYY.chemdays.gr) | `/chemexpo/` + one page per edition at `/chemexpo/<year>/` |
| `/podcast/` | ChemEng Talks podcast | `/actions/podcast/` (a category); alias `/podcast/` |
| `/category/upcoming/` | "Τι τρέχει τώρα;" | homepage "Τι τρέχει τώρα;" + upcoming list on `/actions/` (by event date); alias to `/actions/` |
| `/partners/` | 8 sponsor groups, ~150+ logos, many without links | `/supporters/` with groups (menu anchors for Συνεργάτες, Product Sponsors, Χορηγοί Επικοινωνίας); alias `/partners/` |
| `/contact/` | info@chemecon.org, 4-field form, social links | `/contact/` with a mailto link (the form is dropped) |

## Keep
- Timeline, FAQ, goals text; ChemExpo history; sponsor list and logos; team structure.
- Google Forms for membership / partnership.

## Fix / drop
- Counters showing 0 → only show if real numbers are entered.
- Empty "Suggest an action" heading, empty newsletter box → real link or remove.
- Comments sections and a leftover "test" page → drop.
- Social links: only Instagram at launch; Twitter/X and the others stay as empty fields until the team fills them in.

## Still needed from the team
- WordPress export (Posts + Pages) and photos (team photo for hero, action photos).
- Sticker files (easter eggs), SVG logos, font name.
- Newsletter platform URL, YouTube and Spotify URLs.
