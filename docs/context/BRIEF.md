# Brief

## The organisation
- Name: **Chemecon** — slogan on the current site: "Chemical Engineers Connected"; tagline "Από φοιτητές, για φοιτητές" (by students, for students); sign-off "#Keep_Reacting"; new headline for the homepage: **"Chemecon, we have good chemistry"**.
- A volunteer, non-profit, non-political association of chemical engineering students at NTUA (National Technical University of Athens). Started in 2013 as a course project, a legal association since 2017. About 50 active volunteers per year, from first-year students to PhD candidates.
- Mission: bridge the gap between chemical engineering students and their future profession. It runs seminars, workshops, industry visits, networking events, a podcast (ChemEng Talks) and a yearly conference, ChemExpo (300–500+ participants).
- Funded mainly by cash and in-kind sponsorships; membership is a symbolic fee.

## Goals of the website (priority order)
1. Show what Chemecon is and does, so students join as members/volunteers.
2. Show the actions and ChemExpo, so companies want to become partners/sponsors.
3. Thank and show the sponsors (they expect visible logos).
4. Keep "what's happening now" current without a developer.

## Audiences
| Audience | Top task |
|---|---|
| Chemical engineering students | See upcoming actions, join as member/volunteer |
| Companies / sponsors | Understand reach and past actions, become a partner |
| Team members (editors) | Post news, update actions, sponsors, team |

## Languages
- **Greek** site, with English brand terms kept as they are (Networking Events, ChemExpo, ChemDays, "We have good chemistry"). **Greek only**; no second language for now. Interface strings are kept in `i18n/el.yaml` so English could be added later.
- CMS interface (Pages CMS labels and help text): **English**. Site content: **Greek**. Editor guide: Greek.

## Editors
- Volunteer team (~50 people, changes every academic year), Marketing/IT/Design subteams do most edits. Non-programmers.
- The maintainer wants the site to work like a simple page builder: the layout frame is built by developers, editors compose pages from predefined sections (see CONTENT_MODEL.md).

## Integrations
- Contact: **info@chemecon.org**. Old site had a 4-field form (name, email, subject, message). New site: a plain `mailto:` link only — no form, no form service.
- Join / become partner: currently **Google Forms** — keep linking to them (URLs in `data/site.yml`).
- Newsletter: separate platform — signup via its own link/embed (**URL TBD**).
- Social: **Instagram only at launch** (instagram.com/chemecon_ntua). Facebook, Twitter/X, LinkedIn, YouTube and Spotify stay as empty fields in `data/site.yml`; the site shows only the ones filled in.
- Each ChemExpo has its own external site (chemexpo2024.chemdays.gr etc.) — link to them.

## Constraints
- Free tooling, static site, EU/GDPR: no trackers, no third-party cookies. Embeds (Instagram, YouTube) only via click-to-load or plain links.
- Repo is public: no personal data in `docs/`.
