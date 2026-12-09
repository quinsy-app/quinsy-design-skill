# Craft floor map — where the canon lives

Load this when building or revising a free-tier surface. The canon is NOT
in this skill's prose alone — it is distributed across the design rule set;
this map names the file per concern so the craft is consumed, not
re-derived:

## The L0 canon sources

- Restraint law + expression budget: `../../../rules/08-universal-design-principles.md`
  §1.1 Visual hierarchy (one primary element, one secondary group — the eye
  has a path), §1.3 cognitive load.
- Spacing / type / token discipline: `../../../rules/08-universal-design-principles.md`
  §1.2 Consistency and design system — a new token value must land in
  `design/tokens/tokens.css`; hardcoded hex fails `hex_check.py`.
- State discipline: one box per state, full state matrices —
  `../../../rules/09-atomic-anatomy.md` and `10-atomic-build-pipeline.md`
  (binding: atoms/molecules/organisms defined WITH full state matrices,
  composed up the ladder, landing in the project UI kit).
- Control realism law: controls look like what they do; no object-form or
  animated controls (also binding for delight: see the delight-moments pro
  skill's description).
- Layout tells: `../../../rules/07-layout-tells.md`.
- Motion purpose: `../../../rules/06-motion-with-taste.md` (the
  150-400ms ceiling lives in the motion-presets tokens reference).

## DESIGN.md parity

The surface must match the project's `design/blend/definition.md` (bijective parity):
every declared design decision visible on the surface, nothing on the
surface undeclared. A surface that drifts from DESIGN.md is a finding even
when beautiful.

## Richtungssuche (the direction search — never invent from prose)

Load when a direction decision is on the table. The search order:

1. **The surface contract** (Step 1b): archetype, surface mode, class regime —
   the direction must answer THIS surface's job.
2. **The class baseline** — the class row in the project's blend (design/blend/)
   (per class: sources, n_examples, failures, the baseline vector; e.g.
   brand-marketing: 12 examples, sources stripe/attio/linear/vercel/notion)
   and the class's anti-slop verdicts
   (`class-baselines/anti-slop-verdicts.md`): what the class FORBIDS is not
   a choice — it is the guardrail.
3. **The directions library** — the direction definition in the project's blend (design/blend/):
   the named direction with its parameters and facet dials (50 directions).
   The kernel registry (`kernels/REGISTRY.json`) maps kernelId -> directions.
4. **Name it**: the design page records the direction ID + the class
   baseline it was judged against.

FREE/PRO boundary: FREE names the direction and crafts manually in the L0
canon; PRO compiles it (the ownership compiler, the pack pipeline). The
compiled proof of the whole library lives in `forge/design-packs/example-pack/ (Quinsy Forge only, not part of this skill)`
(calibration, renders, target-vector.json).

Customer project: the direction is the pack definition (definition.md +
target-vector.json + calibration/) — no library lookup.

Rule (from the design-directions asset map): NEVER invent a direction
from prose — cite the ID from the library.

## Consumption rules

1. Cite the rule file + section when a craft decision is challenged —
   never a taste argument.
2. Never invent a token value; missing primitives are reported and defined
   with their state matrix (KIT-R1), not improvised per screen.
3. The kit is the source: `design/ui-kit/component-sheet.html` (the
   hex allowlist base) — kit_only_lint enforces.

## The archetype table

the archetype conventions in the project's blend (design/blend/) — one row per
class in the design library: the Haltung from the measured vector, the
break target, the delight slot, the direction candidates. The Haltung
comes from the measured numbers, never from the v2 prose. The row is
CONSUMED by the Richtungssuche — the design page cites the row, never
copies it.
