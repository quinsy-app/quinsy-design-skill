# Floor (load before every UI edit)

Mechanics, not direction. The blend decides the look; this file decides what a screen must never fail.
A Refuse item can be earned by the blend: record it as a waiver in `design/blend/attributes.json` (`waivers`: rule, reason,
evidence file). A waiver without a reason or without an evidence file (a measurement that refutes the finding) is refused;
"the tool is wrong" or "no network" is a bug report, not a waiver. Unrecorded exceptions are findings.

## Measured (tools/render.py + tools/conform.py; HARD blocks the screen)
- C01 HARD no horizontal scroll at 1440, 760 and 390, and no element running past the viewport. `overflow-x: hidden` on
  html or body hides the scroll bar, not the cut-off element: the probe measures every element, so it is a finding, not a fix.
  An element clipped by its own container (a bleed inside a section with `overflow: hidden`) is fine.
- C02 HARD no text under `attributes.type.minPx` (default 11 px), and no label inside a drawing under `type.minSvgPx`
  (default 9 px) at any width: SVG text scales with its drawing.
- C03 HARD motion needs a `prefers-reduced-motion` rule.
- C04 HARD the primary action sits inside the first viewport at 1440 and at 390 (`attributes.primaryAction`).
- C05 HARD CSS colours come from the palette (tolerance `driftTolerance`, default 3); new colours are added as `derivedColors` with a reason.
- C06 HARD the dominant face is one of `type.families`; a model-default face is advisory until the blend names it.
- C07 HARD accent share of the render stays under `accent.shareCeiling`, and no single viewport-high band carries more than
  three times the ceiling (a page that spends all its accent in one hero is not "under the ceiling").
- C08 HARD void share stays above the floor of the surface kind (`void.floors`).
- C11 HARD contrast 4.5:1 for text, 3:1 for large text (24 px, or 18.66 px bold); invisible elements are not counted.
- C09 advisory drift from `target-vector.json` (saturation, symmetry, void). C10 advisory tap targets under 44 px at 390.
- C12 advisory longest transition over the motion budget.
- C13 HARD, NEVER WAIVABLE render integrity: every own file loads (stylesheet, fonts, images, scripts), every CSS
  variable used is defined, the main font is the loaded face and not a fallback. Ship fonts beside the page; a render
  without network must look like the real page.
- C14 advisory a secondary font that did not load.
- C15 HARD (persuade, read, the board) no repeated section skeleton: two neighbours with the same fingerprint, one
  fingerprint three times, or one recipe twice. Advisory on app screens.
- C16 HARD a row of three or more equal boxes as section structure in two or more sections (the card page); one is advisory.
- C17 advisory a section without `data-beat` or `data-recipe`; HARD in assembler mode (`attributes.json` `"mode": "assembler"`).
- C18 HARD placeholder text on the page: lorem ipsum, "placeholder", "image here", TODO, xxx, `[...]`. Real words from
  `design/world.md` or nothing.
- C19 advisory a group of three or more empty filled shapes in a parent without text (grey bars standing in for a chart,
  a photo or a product). Draw the real artefact, or label it (`aria-label`, `role="img"`) if it is a true ornament.

## Proven (tools/preflight.py + tools/phase.py)
- P01 HARD the builder and every critic passed the vision check before judging pictures.
- P02 HARD every review carries EVIDENCE: reviewer model (not the builder's), `context: fresh`, sha256 of each render seen.
- P03 HARD the owner's yes is never copied from a project file. With the hook installed (`tools/hook.py`) it must be
  words the owner sent in the chat; the hook records them signed.
- P04 HARD at most 7 active lessons, none contradicting another (`tools/lessons.py check`).

## Seen (builder and critic look at the PNGs; findings cite element and file)
- F01 the first viewport is a thesis: after one viewport the visitor could say what the product does (memory test).
- F02 every section answers "which beat am I?"; the headlines alone tell the story.
- F03 no clipped text, no overlaps, hairlines present, spacing rhythm intact at 390.
- F04 states designed and visible: hover, focus, disabled, loading, error, empty, selected.
- F05 controls use the blend's control recipe everywhere, app chrome included.
- F06 every motif on the page is traceable to a product fact (motif rule, method/blend.md). The test: strike it out; if
  no information is lost, it is decoration.
- F09 the page is built around the product's object (`product.md` Object), shown in parts, states or use; a device
  frame with a screenshot is not the object.
- F08 the board makes the owner feel the direction in the first second and tells a chapter arc; a token sheet is not a board.
- F10 words inside drawings (tags, stamps, labels) follow the page's language and the world's facts; trade terms are right.
- F07 app screens carry at least two signature devices from `designer.md` in chrome and controls (app-graft).

## Refuse (category defaults; unchosen, rewrite the element; catalog: rules/01-slop-tell-catalog.md)
- R01 same-size icon + heading + text cards as the page structure; nested cards.
- R02 a rounded icon tile above every heading.
- R03 hero-metric template (big number, small label, supporting stats).
- R04 a gradient the blend does not declare; the purple-to-blue default; a default indigo accent.
- R05 six accent colours; the cream + thin serif + italic accent + pill buttons cluster when nobody chose it.
- R06 kicker or numbered label above every section unless the sequence carries information.
- R07 decoration standing in for content: glow, glass, stripes, sparkline filler.
- R08 sentence-case emptiness: lorem, placeholder names, invented statistics or testimonials.

Rules without an id are not enforced. Add an id and a check, or drop the rule.
