---
name: typography
description: "Use when selecting, pairing, or scaling brand and product typography. Do not use: do not use to pick colours or layout; it sets the type scale and the pairing."
version: 0.1.0
metadata:
  status: curated
  source: quinsy-design (standalone edition of the Quinsy Forge typography skill)
---

# typography

Typography carries the brand's voice and the product's hierarchy without drawing attention to itself. Every typeface choice translates the brand persona, product surface, and language requirements into a legible, contrast-checked system using Google Fonts, system fonts, or licensed project fonts — never a fixed bundled list.

## Examples

- Read `references/golden.md` for a worked example on the reference world and `references/negative.md` for what the critic refuses.

## Principle

- **Invisible legibility first.** Letters must be unambiguous at small UI sizes (11–16 px): generous x-height, open apertures (`c`, `e`, `s`), and clear distinction between `I`, `l`, `1`, and `0`, `O`. Line length stays at 50–75 characters for body copy; line height holds 1.2–1.5 (120–150%) for body and 1.1–1.25 for display.
- **Contrast over conflict (pairing).** Pair at most two core typefaces: a **Display / Brand** face for headlines and marketing, and a **UI / Body** face for interfaces and long-form reading. Add a **Monospace** face only when code, hashes, timestamps, or aligned figures require it.
- **Shared DNA.** Paired faces must either belong to one superfamily (e.g. sans + serif of the same family) or share matching x-height and stroke proportions.
- **Medium and language before taste.** A face must hold both at 12 px on a dense desktop screen and at display scale, and must support every required script, diacritic (e.g. German umlauts), and currency symbol.
- **Functional UI features.** Check OpenType tabular figures (`font-variant-numeric: tabular-nums`) for aligned tables and metrics, variable-font weight coverage (400, 500, 600, 700), and optical sizing at large display sizes.

## Procedure

1. **Read context.** Read `design/world.md` (the product, its surfaces: desktop app, web app, mobile, marketing; the user's language and target locales), the blend's `design/blend/definition.md` (type voice, persona numbers: formality, warmth, structure, modality, depth) and `design/blend/card.md` (emotion target, never-list). Faces in the user's own brand assets are locked and win.
2. **Map indicators.** Load `references/pairing-and-indicators.md` to translate the brand personality, product type, and accessibility constraints into typographic traits (x-height, contrast, serif vs. geometric/neo-grotesque/humanist sans, tabular figures).
3. **Propose 2–3 tailored systems to the user.** Never pick silently. Present 2–3 distinct pairings (Display + UI/Body + optional Mono) from Google Fonts or OS system stacks, each with:
   - **Brand & UX rationale:** how the pairing carries the persona and fits the target surface (referencing x-height, apertures, character distinction, and contrast).
   - **Implementation starter:** scale ratio (`1.125`–`1.333`), base size (`14 px` dense tool / `16 px` general), weights, `tabular-nums`, tracking for uppercase labels, and Google Fonts / fallback stack.
   - **Licensing & locale check:** confirm Open Font License / system availability, variable-font weight footprint, and full glyph coverage (umlauts, special symbols).
4. **Apply microtypography rules.** Enforce true typographic quotes, en/em-dashes instead of hyphens where grammar requires, clean kerning, and orphan/widow prevention (`text-wrap: balance` for headings, `pretty` for body).
5. **Write into the blend and the tokens.** Record the user-confirmed faces in the type voice section of `design/blend/definition.md` (display, body, optional mono, with the pairing rationale, weights, tabular-numeral rule and fallback stack), then write them as custom properties into `design/tokens.css` (`--font-display`, `--font-body`, optional `--font-mono`, the scale steps and line heights).

## Rules

1. Never limit choices to a bundled font directory. Propose from Google Fonts, OS system fonts, or owner-supplied licensed fonts.
2. Maximum two core typefaces (Display + Body), plus Monospace only for code, IDs, or tabular data.
3. Every pairing cites both its persona fit (`why`) and its surface legibility (x-height, glyph distinction, `tnum`).
4. Never pair two competing display faces or two nearly identical sans-serifs with clashing x-heights.
5. Verify German umlauts and target-locale glyphs before recommending any Google Font.

## Done Evidence

- `design/blend/definition.md` (type voice) names the user-confirmed display and body faces (plus mono if needed) with the pairing rationale, scale, line height, microtypography and `tabular-nums` rules, each with its why.
- `design/tokens.css` carries the faces, the scale and the line heights; no screen names a font family directly.
- The board and every screen load the named faces via Google Fonts or a system stack (no missing fallback).

## Failure Modes

- **Bundled-list lock-in.** Picking only from a handful of remembered defaults instead of matching the brand's persona, medium, and language. Always derive from `references/pairing-and-indicators.md` and propose 2–3 distinct Google Fonts or OS pairings.
- **Clashing x-heights.** Pairing a tall geometric display face with a compact body face without comparing lowercase `x` height and apertures at 14 px and 32 px. Verify shared DNA or use a superfamily.
- **Missing tabular figures (`tnum`).** Tables, run durations, and cost figures jitter horizontally when proportional numerals are used. Require `font-variant-numeric: tabular-nums` on every data and metric surface.
- **Unchecked diacritics or weights.** Recommending a display face that lacks German umlauts (`äöüß`) or the needed weights (400, 500, 600, 700), causing jarring browser synthesis or system fallback mid-word.
- **Unbounded line measure and height.** Body paragraphs wider than 75 characters or display headings at 1.5 line-height lose hierarchy and scan speed. Enforce 50–75 chars measure, 1.1–1.25 display leading, and 1.4–1.6 body leading.

## Microtypography & Screen Checks

- **Glyph distinction:** verify `I`, `l`, `1` and `0`, `O` remain unmistakable at 11–13 px in dense UI labels and monospace logs.
- **Optical & responsive sizing:** tighten display tracking (`-0.01em` to `-0.02em`) above 48 px, widen uppercase badge tracking (`+0.05em` to `+0.1em`), and apply `text-wrap: balance` on headings.
- **True punctuation:** use proper typographic quotation marks, en/em-dashes instead of hyphens where grammar requires, and avoid orphan single words on the last line.

## Pairing & Scale Quick Reference

| Surface / Role | Scale Ratio | Base Size | Line Height | Key Feature |
|---|---|---|---|---|
| Dense operational tool / desktop app | `1.125`–`1.200` | `14 px` | `1.2`–`1.4` (UI), `1.5` (prose) | High x-height, `tabular-nums`, clear `I`/`l`/`1` |
| Standard SaaS web app | `1.200` | `15`–`16 px` | `1.4`–`1.6` | Variable weights `400`/`500`/`600`, clean apertures |
| Editorial / brand marketing surface | `1.250`–`1.333` | `16 px` | `1.1`–`1.25` (display), `1.55` (body) | Serif + sans contrast or superfamily harmony |
| Code, IDs, hashes, cost metrics | `1.000` (base) | `13`–`14 px` | `1.6` | Monospace with `tabular-nums` and zero slash ambiguity |

## When to Escalate

- If the owner wants a commercial webfont outside Google Fonts or OS stacks, record the license requirement and fallback stack in the type voice section of `design/blend/definition.md` and ask the user for explicit approval before `design/tokens.css` references it.
- Always specify an explicit fallback stack (`system-ui, -apple-system, sans-serif` or `Georgia, serif` or `ui-monospace, monospace`) alongside Google Fonts so offline or restricted environments render cleanly.

## References

- `references/pairing-and-indicators.md` — indicator matrix, pairing rules, and digital microtypography checklist.
