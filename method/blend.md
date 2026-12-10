# Building the blend

A blend is a NEW design approach made from two strands: a SKELETON and an INTRUDER. It is not an average.

## Roles
- **Skeleton** (one reference, or two that agree): owns palette, type voice and composition METRICS (void
  share, symmetry, density, rhythm). Choose the reference that best serves the product's job and audience.
- **Intruder** (one reference): may import motifs, ONE accent colour, ONE letterform sample and texture/grain.
  Never the page architecture.
- **Anti-references**: become the never-list (name the concrete traits: "no neon gradients", "no centred
  hero", "no rounded pill buttons").
- **Page architecture** belongs to neither: it comes from the blend's own structure family (craft-loop.md),
  chosen from the persona and the product's job.

## Dosage: the 20% splice quota (area semantics)
The intruder OWNS about 20% of the page's section and decision surface at FULL strength; the other 80% is the
skeleton. Do not dilute the intruder to a faint tint everywhere: that produces mush. Write
`design/blend/splice-plan.md` with 3-6 entries `{surface, element, treatment, why}` whose share adds up to
about 20% (e.g. "pricing: the plan builder as a ticket object", "landing: one band of torn-poster type",
"dashboard: the next delivery drawn as the product's own object"). Object treatments belong to sections and
imagery; controls stay typographic (`specs/CONTEMPORARY-CANON-SPEC.md`). In this skill the quota is 20%.. The critic counts them.

## Persona mix
Persona of the blend = axis-wise weighted mean, skeleton 60 / intruder 40, THEN a new prose portrait (3-5
sentences) written for the mix. Never inherit a reference's mood verbatim. Declare a NEW emotion target in
one or two words.

## Control language (mandatory)
Define the blend's button, input, chip and table recipe in `definition.md` (border, fill, radius, shadow,
type, states). Controls are a distinctness axis: generic outline or pill buttons betray a blend. Use the
recipe everywhere, including app chrome.

## Files (design/blend/)
- `card.md`: skeleton, intruder, dosage, emotion target, never-list, one-line vibe.
- `definition.md`: palette with shares (field, ink, muted, line, accent; contrast ratios), type voice (pair,
  scale ratio, tracking, case), composition metrics, control language, motion budget, persona numbers + prose.
- `designer.md`: signature devices (3-5), rhythm plan (loud/calm alternation), motion vocabulary, copy voice,
  what each surface type (landing, pricing, app) does in this blend.
- `splice-plan.md`: as above.
- `board.html` + render: the vocabulary sheet the user approves before any screen.

## Donors
Liked references that are neither skeleton nor intruder may donate single rows (a label logic, a table
density, a motion), each logged in `designer.md` with its source. A donor never brings a palette or a skeleton.
If a liked reference contains something from the anti-references, the anti-reference wins for that element.

## Gates before screens
- Distinctness: put board.html beside each reference. Shared palette with one reference = warning; shared
  palette + composition = fail (you copied, not blended).
- Fidelity: every row of every transfer table has a place in definition/designer or is consciously dropped
  (write why).
- User yes on the board.

## Codify the blend (mandatory, `tools/codify.py`)
Prose is the story of the blend; two files are its checkable form. Neither copies any other tool's schema.
- `design/blend/target-vector.json`: the eight persona axes as numbers, numeric targets (mean saturation, symmetry, void
  share) MEASURED from the references with the 60/40 skeleton weighting, tolerances, `sources` (every number traces to a
  file), `surface_overrides` per surface kind (a dashboard is not a landing page).
- `design/blend/attributes.json`: palette as `#rrggbb` roles, accent hex with `shareCeiling` and a written `rule`, void
  floors per surface kind, contrast, faces (real names as they appear in `font-family`; `conform.py` C06 compares them) and minimum text size, motion budget compiled from persona tempo, touch size,
  states per surface, primary action selector per screen, `waivers` (rule + reason), `derived` entries with reasons.
`codify.py init --skeleton N --intruder M` weights the references 60/40 (donors 0; without `--intruder` the rest share the 40) and fills the measured numbers and leaves everything else null; you decide the rest and `validate` says what is
still open. The critic and `conform.py` check every screen against these files, so a number you cannot defend is a number
you do not write.

## Motif rule (the board gate)
Every motif on the board (shape language, drawn object, pattern, ornament) names the product fact it carries ("this arc is
the course of a treatment"). Test: remove the motif; if no information is lost, it is decoration and does not pass the
board. Drawn illustration gets a small grammar in `designer.md` (stroke weight, perspective, annotation style) that the
critic checks, so drawings do not drift from screen to screen.

## No references, or an owner who wants options
Written moods from the model alone converge on the category default, so derive instead:
1. Name the category default (what this kind of product always ships) and its predictable opposite. Both are the rut.
2. List seven candidate worlds from the audience's culture (its notation, publications, places, rituals, graphic
   traditions), not from the tools they operate. Cover at least three material families. Near duplicates count once.
3. Reject candidates that your default faces and palettes would reach anyway (see `rules/FLOOR.md` R05 and the model
   default faces in `tools/conform.py`).
4. Show the owner three cards on the board: the strongest candidate, the strongest alternative, and the category standard
   played straight as a quiet door. The owner picks; a pick by the owner beats any derivation.
