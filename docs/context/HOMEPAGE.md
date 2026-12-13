# Homepage and menu — what the team asked for

Sources: the team's notes (Greek, summarised here) and the hand sketch
`assets/sketches/home-sketch.png`. Where they differ, the notes win; the sketch shows order.

## Menu (header)
Logo (left, links home) then:
1. **Το Chemecon** → About us (Στόχοι / goals, Ιστορική αναδρομή / history), FAQ
2. **Δράσεις** (actions) → by category
3. **Η ομάδα** (the team)
4. **ChemExpo**
5. **Υποστηρικτές** (supporters) → Συνεργάτες (partners), Product Sponsors, Χορηγοί Επικοινωνίας (communication sponsors)
6. **Επικοινωνία** (contact)
7. **Join us** — styled as a button (red)

## Homepage sections, in order
1. **Hero** — full-width team photo, headline "Chemecon, we have good chemistry".
2. **"Chemical Engineers Connected" block** — who we are; the goals (Στόχοι) shown visually (icons/illustrations, not a wall of text). Old site had 4 value points — reuse them.
3. **Δράσεις** — the action categories as visual tiles/bubbles linking to each category (sketch shows ~6 rounded shapes).
4. **Τι τρέχει τώρα;** (what's happening now) — two cards side by side: Instagram (latest posts / follow link) and the next big thing (e.g. "Coming soon: ChemExpo"). Editors must be able to change this card easily.
5. **"We have good chemistry"** — photos from actions (gallery / scrolling strip).
6. **Χορηγοί** (sponsors) — logo slider at the bottom.
7. **Footer** — contact details (info@chemecon.org), social links, newsletter, Join us / become partner links, "#Keep_Reacting".

All sections must be editable (and reorderable/removable) from the CMS — see CONTENT_MODEL.md.

## Notes for the agent
- Instagram: no third-party embed script (GDPR, and it breaks when tokens expire). Do a card with a few editor-uploaded images + "Follow @chemecon_ntua" link, unless the maintainer decides otherwise.
- Sponsor slider: CSS-only marquee, pauses on hover/focus, static grid when `prefers-reduced-motion`. There are 150+ sponsors over the years — homepage shows only the ones flagged "featured".
