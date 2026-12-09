# The craft rubric — C1-C15 with thresholds (the quality law)

The rubric the craft loop judges against. Each criterion is a LAW (engine
canon), not a preference; the CLASS-specific measured values (the numbers the
project's compiled design pack carries) refine the thresholds, never replace
them. Score C1-C15; any C1/C5/C7/C12 failure blocks the batch.

| # | Criterion | Threshold |
|---|-----------|-----------|
| C1 | Restraint: one accent idea per surface; accent <=8% of surface area; reviewer can name the accent in 5s, and the accent is not the first thing seen | pass/fail |
| C2 | Type: L0 scale 1.25 ratio, 6 steps; body 16-18px / 1.6 / 60-75ch; display tracking -2..+2%, clamp heroes; no DNA display faces outside splice | all pass |
| C3 | Spacing: 4px grid; section padding clamp(4rem,10vw,9rem); container 1120-1200px; paddings scale with EXPRESSION/TEMPO axes (section 13.3) | formula-derived |
| C4 | Color: one background family, one ink family, ONE accent, semantic reserved; borders 1px at 8-12% ink; radius 8-12px; dark mode true-dark first-class | all pass |
| C5 | Tokens: three-tier architecture, purpose-named roles, state matrix, dark-mode parity, multi-surface inheritance; DESIGN.md frontmatter mirrors tokens.css verbatim (bijective law, same-commit drift check) | 0 drift |
| C6 | Specimens: catalog parts drawn in locked tokens with full states; organisms reference-anchored; interchangeability check passed | full states |
| C7 | States: hover (transform + elevation <=4px, 150-200ms), focus-visible 2px accent ring, active, disabled 50% + not-allowed, loading skeletons, designed empty void + one action, error inline + summary (role=alert), success auto-dismiss | every surface |
| C8 | Hierarchy: scale -> tone -> whitespace ordering, asymmetrical focus, optical alignment, grid rhythm | pass |
| C9 | Copy: verb-first buttons ("Delete project", not "Yes"); errors say how-to-fix next to the break; empty states point forward; one voice, tone by stakes; links describe destination; buyer-language nouns, implementation nouns fail | 7 rules |
| C10 | Forms: persistent labels, blur validation preserving input, keyboard-complete flows | pass |
| C11 | Motion budget at craft level: 150-400ms ease-out, no springs, reduced-motion kill switch; motion-never-owns-state (details in design-interactions) | pass |
| C12 | Control realism: controls are typographic/geometric primitives, never object-form (plaque/plate/stamp/ribbon); object-form only as a declared splice entry | pass |
| C13 | Media slots: every section declares `mood` / `detail` / `none`; distribution follows EXPRESSION; authentic product captures, one icon family, inline-SVG diagrams; real UI inside bento cards | all sections |
| C14 | Void rhythm: lightness is UNEVEN whitespace — per-section void mean + std-dev measured, not a high global void | measured |
| C15 | Brand laws: thesis, 60-30-10 tokens, verbal lexicon, exception ledger, three boards; thesis survives competitor-substitution test | pass |

## Method

1. Read the locked direction (structure_id, mode, view list) — never re-decide a lock.
2. Tokens first: emit/extend tokens.css, then mirror DESIGN.md in the same commit (single writer: the craft pass).
3. Specimens: draw catalog parts with full states before screens.
4. Screens: one high-fidelity screen per view, all states, real copy, catalog parts only.
5. Composition: apply hierarchy, surface-mode rules (operate 12% chrome, persuade falsifiable headline, read 62-75ch, experience escape), class regime (chrome conventional in CONVENTION-FIRST, creativity inside the work surface).
6. Copy pass with the 7 writing rules; media placement through declared slots.
7. Drift check: DESIGN.md vs tokens.css in the same commit.

## Lightness + media rhythm

Full-page capture for any visual check (not viewport). Void measured per
section. Section paddings scale from the direction's EXPRESSION/TEMPO axes
by formula — no per-pack judgment. Media slots (`mood`/`detail`/`none`)
declared per section and placed by the craft loop; design-critic checks
target vs rendered.

## Evidence rule

Every craft claim cites file:line or the exact rendered surface. A visual
claim needs a rendered inspection; a token claim needs the tokens.css line.
Findings without evidence are dropped.

## Report shape

One consolidated table: criterion, verdict, evidence, locations. Final
verdict: **Approve / Needs changes / Block**. Strengths section (which craft
decisions beat the default). Considered-but-rejected section (alternatives
inspected and declined with reasons).

## Pro vs Free

FREE: the L0 canon (restraint law, type scale, spacing, state discipline,
control realism), standard gates, DESIGN.md bijective parity. PRO: ownership
compiler token emission, facet dials applied to spacing/type, recipe variants
(per-surface section-recipe sheets), archetype convention sections,
media-slot dialing by EXPRESSION.

## Archetype conventions (conditional sections — load only when PROJECT.md declares the archetype)

- **native-mobile** — iOS/Android tab/push/modal, per-tab state, platform-native chrome.
- **native-desktop** — macOS/Win/Linux menu/window/dialog conventions.
- **native-watch** — glanceable layouts, 192dp-first, 2-level hierarchy, complications.
- **browser-extension** — MV3 popup/side-panel/options assignment, service-worker lifecycle.

These payloads ship as data files under the pack; this skill only routes to
the right section.

## When not to use

- Direction not yet locked — use design-directions first.
- The ask is a critique/verdict — use design-critic (review is read-only; fixes preserve the styling system and tokens).
- Micro-interaction choreography details (duration tiers, easing semantics, lead/follow, the five microinteraction jobs) — use design-interactions.
