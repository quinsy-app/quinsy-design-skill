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
