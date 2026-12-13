# Design

This file overrides any palette or font the taste skill would choose.

## Palette (from `assets/palette/palette.jpg`)
| Token | Hex | Use |
|---|---|---|
| `--color-primary` | `#7F0707` | Brand red: buttons, links, accents, logo |
| `--color-secondary` | `#173149` | Navy: header/footer backgrounds, dark sections, headings |
| `--color-accent` | `#B6C0DD` | Lavender: soft section backgrounds, tags, highlights |
| `--color-cream` | `#F1E4D1` | Warm section background |
| `--color-surface` | `#ECE7E5` | Light grey section background, cards |
| `--color-bg` | `#FFFFFF` | Page background |
| `--color-ink` | `#231F20` | Body text (the near-black used in the logo) |

The logo files use a slightly different red (≈ `#7E1416`). Use `#7F0707` for UI; never recolour the logo files.

### Contrast (WCAG, checked)
OK for text (≥ 4.5:1):
- white on red 10.9 · white on navy 13.4 · ink on white 16.3
- red on cream 8.7 · red on grey 8.9 · red on lavender 6.0
- navy on cream 10.7 · navy on grey 10.9 · navy on lavender 7.4
- ink on cream 13.0 · ink on grey 13.3 · ink on lavender 9.0

NEVER for text: red on navy (1.2), ink on navy/red (≈1.2–1.5), white on lavender/cream/grey (< 1.9), lavender on cream/grey.

### Section backgrounds editors may pick
white · cream · grey · lavender · navy (text switches to white) · red (text switches to white). Templates pick text/link colours automatically from the background.

## Typography
- Logo uses a slab-serif, typewriter-like face (exact font unknown; the logo files are used as images).
- Headings: **Roboto Slab** — a slab serif with Greek support that echoes the logo.
- Body: **Roboto** — full Greek support.
- Both open licence, woff2 with Greek + Latin subsets only. (The old site used Poppins for headings, which has no Greek glyphs.)
- Self-host woff2 in `static/fonts/`. No Google Fonts CDN.

## Logo files (`assets/logo/`)
| File | Use |
|---|---|
| `logo-horizontal-color.png` | Default header logo on light backgrounds |
| `logo-horizontal-white.png` | On navy/red/photo backgrounds (transparent PNG, white) |
| `logo-horizontal-black.png` | Single-colour / print |
| `logo-badge-red-circle.png` | Favicon / social avatar / app icon |
| `mark-hexagon-black.png`, `mark-hexagon-red-podcast.png` | Hexagon mark alone; decorative use (e.g. section dividers, bullets) |
| `powered-by-chemecon.png` | Footer of event sub-sites / partner materials |
PNG only for now; SVG versions are requested from the design team — switch to SVG when they arrive.

## Tone & feel
- Student-run, energetic, a bit playful ("we have good chemistry", "#Keep_Reacting"), but credible enough for corporate sponsors.
- Chemistry motifs (hexagon/benzene ring, gear from the logo) used sparingly as graphic elements.
- **Easter eggs:** the design team's stickers appear in a few places (small, hidden-ish, e.g. on hover, in corners, 404 page). Sticker files TBD → `assets/stickers/`.

## Imagery
- Real photos of the team and actions. The homepage hero is a team photo.
- Photo files TBD → `assets/photos/`.
- No stock photos.
