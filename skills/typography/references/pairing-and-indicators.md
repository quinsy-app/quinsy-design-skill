# Typography Pairing, Indicators & Checklist

Load this reference during step 2 of `design/typography` when translating brand personality and product surface into concrete font pairings.

## 1. Brand & Product Indicator Matrix

| Brand / Product Indicator | Typographic Translation | Example Directions (Google Fonts / OS) |
|---|---|---|
| Personality: tradition, trust, editorial, fintech | Classic or transitional serif with refined stroke contrast paired with a clean UI sans | Newsreader, Instrument Serif, Playfair Display, Baskerville + Inter or DM Sans |
| Personality: modern, tech, efficient, SaaS | Geometric or neo-grotesque sans-serif with clean terminals and neutral clarity | Inter, Plus Jakarta Sans, Space Grotesk, Work Sans |
| Personality: approachable, friendly, creative | Humanist sans-serif with open apertures and subtle warmth, or soft serif accent | DM Sans, Nunito Sans, Lato, Figtree, Fraunces |
| Product: data-heavy UI, dashboard, desktop tool | High x-height, tabular figures (`tnum`), unambiguous `I`/`l`/`1` and `0`/`O`, compact legibility | Inter, IBM Plex Sans, Roboto, system-ui |
| Product: editorial, long-form reading, docs | Balanced rhythm, comfortable counters, 50–75 char measure, serif or humanist sans body | Source Serif 4, Newsreader, Source Sans 3 |
| Constraint: strict accessibility (WCAG) | Wide counters, strong glyph differentiation, generous spacing | Atkinson Hyperlegible, Open Sans, Lexend |

## 2. Pairing Rules (Contrast Over Conflict)

- **Serif Display + Sans Body:** editorial authority with crisp UI readability.
- **Sans Display + Serif Body:** structured, technical framing with comfortable long-form reading.
- **Superfamily pairing:** safest structural harmony — same x-height, stem weight, and proportions across weights and styles (e.g., `IBM Plex Sans` + `IBM Plex Serif` + `IBM Plex Mono`, or `Roboto` + `Roboto Slab`).
- **DNA check before pairing:** compare lowercase `x` height, aperture openness (`e`, `c`, `a`), and stroke contrast at 14 px and 32 px side by side.

## 3. Digital Implementation & Microtypography Checklist

1. **Medium & sizes:** test both the 12 px badge/label on mobile/dense desktop and the hero heading at 48–64 px.
2. **Line height & measure:** body `1.4`–`1.6` (`50–75` chars/line), compact UI `1.2`–`1.4`, display `1.1`–`1.25`.
3. **Tabular numbers (`tnum`):** enable `font-variant-numeric: tabular-nums` on all tables, costs, timestamps, and metrics.
4. **Microtypography:** true typographic quotes, proper dashes (en/em-dash), optical tracking on uppercase labels (`+0.05em` to `+0.1em`), `text-wrap: balance` on headings.
5. **Licensing & language:** verify OFL / webfont license, variable-font weight payload, and full diacritic coverage (German umlauts `äöüß`, currency symbols) before committing to the spec.
