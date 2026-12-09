---
name: design
description: "Build or review UI components and layouts to eliminate AI visual slop. Names specific tells: purple-to-blue gradient, default indigo accent, icon-in-a-chip above every card, same-weight cards hiding priority, cream+terracotta tasteful cluster, six accent colors, nested cards, missing states. Use when designing or implementing any component, screen, or layout — always before presenting to the owner. Do not use: do not use to draw a screen; it reviews built UI against the tells."
metadata:
  status: curated
  source: quinsy-forge
---

# Anti-Slop: Design & Visual Craft Integrity

## Principle

A handful of visual patterns reliably signal that an interface was generated rather than designed: oversaturated
gradients, nested shadow-on-shadow cards, missing interaction states, and colors pulled straight from a palette picker
instead of a token system. Every new surface is checked against this list before it is presented, because visual slop
undermines trust in the product even when the underlying functionality is correct.

## When to Load

- Before implementing or reviewing any new component, screen, or layout change.
- Before presenting a design artifact at a human gate.
- During a fresh-eyes audit of a shipped surface that feels generic or visually noisy.

## On-Demand References

- Read `../../rules/01-slop-tell-catalog.md` for the full enumerated tell catalog
  before reviewing any designed surface. The catalog names 25+ specific tells by category.
- Read `../../rules/03-scored-design-gate.md` for the 0–100 scoring system and
  the ≥80 threshold that must be met before any surface is presented.
- Read `references/source.md` for the public hierarchy tactics. It does not add a tell.

## Rules

### 1. 60-30-10 Restraint
Compose each surface from roughly 60 percent calm neutral surface, 30 percent secondary container or ink color, and no
more than 10 percent intentional accent. Reject purple-to-cyan gradients, gradient text using background-clip, and neon
borders on dark backgrounds; these patterns consume attention without adding meaning. A gradient the design system declares (`--gradient-<name>` in tokens.css, the owner's own kept exactly) is the brand's finish: keep it where it is named, and never strip it (design_lint QF-UI-11 fails a declared gradient no surface uses). A gradient the design system does not declare still fails.

### 2. Mode split
Persuade and Experience may be large when the signature is the job. Operate and Read stay scannable and use the layer 5 words. A workbench, a second chrome state, and a side panel are structures. They are not tells. A nested card that only decorates still fails.
Never nest a bordered or shaded card inside another card when whitespace or a subtle hairline divider would separate
the content just as clearly. Stacked containment layers are the most common tell of unreviewed generated UI.

### 3. Complete Interaction States
Design and implement default, hover, focus-visible with at least 3:1 contrast ring, active, disabled, loading with a
skeleton, empty, and error states on every interactive view. A component missing any of these states is not finished,
regardless of how polished the default state looks.

### 4. Motion and Token Discipline
Animate only transform and opacity properties, using 120 to 240 millisecond ease-out curves with a
prefers-reduced-motion fallback. Consume semantic CSS variables from the tokens file rather than bare hex literals;
a hardcoded color value outside the token definition is a defect, not a style preference.

### 5. Restraint Over Density Mimicry
Favor generous whitespace and a clear visual hierarchy over cramming controls to look "feature-rich." Density that
mimics a dashboard screenshot without a reason specific to the task confuses users rather than impressing them.

## Procedure

1. **Name the tells first.** Read `../../rules/01-slop-tell-catalog.md`. For each
   tell in the catalog, state: present or not present. A surface with a named tell is not
   presented. It is fixed. "Generic" is not a finding. "Purple-to-blue gradient on the hero" is.
2. Review the palette against 60-30-10. Flag any gradient, neon accent, or multi-accent cluster.
3. Check the grammar: does the surface's density and hierarchy match the declared surface type
   (see `../../rules/02-output-grammars.md`)?
4. Walk the component tree and flag any card nested inside another card without a documented reason.
5. Enumerate the eight required states for each interactive element: default, hover, focus-visible,
   active, disabled, loading, empty, error. Any missing state is a Reflex finding.
6. Run `python3 forge/skills/forge/gate-check/scripts/hex_check.py (Quinsy Forge only, not part of this skill) .` and `python3 forge/skills/forge/gate-check/scripts/token_naming.py (Quinsy Forge only, not part of this skill) --root .` on the changed files and resolve every reported violation.
7. Verify motion respects the duration budget and the reduced-motion fallback.
8. **Score the surface** (0–100 per `../../rules/03-scored-design-gate.md`).
   Fix until ≥80. Record the score stamp in the ledger before presenting.

## Done Evidence

- `python3 forge/skills/forge/gate-check/scripts/hex_check.py (Quinsy Forge only, not part of this skill) .` and `python3 forge/skills/forge/gate-check/scripts/token_naming.py (Quinsy Forge only, not part of this skill) --root .` exit 0 on the files this change touched.
- A second accent, or a card inside a card, changes a surface that can be presented into one that cannot. Fix the tell, then record the score. The score does not choose the fix.
- Zero named tells from 01-slop-tell-catalog.md are present on the surface.
- A documented list of the eight states exists for each interactive component.
- The palette review confirms the 60-30-10 ratio.
- **Score ≥80** recorded as a design stamp in `design/critic/` for the surface.

## Anti-Patterns (Forbidden vs Required)

**Forbidden:**
- A hero section using `background: linear-gradient(135deg, #7c3aed, #06b6d4)` with gradient text.
- A settings card nested inside the page's outer card with two separate box-shadow layers.
- A button with only a default and a disabled state defined.

**Required Instead:**
- A calm neutral background with one deliberate accent color used sparingly for the primary action.
- A single containment layer separated from the page by whitespace or a hairline divider.
- All eight states defined and verified, including a tested focus-visible ring.

## Failure Modes

- A surface that passes the mechanical hex check but still reads as generic because every color came from one default
  palette with no deliberate hierarchy. Hex checks catch token violations; they do not catch taste violations.
  The named tell catalog catches taste violations.
- Motion that respects the duration budget on desktop but ignores `prefers-reduced-motion` on mobile browsers.
- A score of 72 presented as "mostly ready with a few issues." The threshold is 80. Below 80 is not presented.
- Fixing the score without reading the specific findings first. The score number is for tracking; the findings
  are for fixing. Reading the catalog produces findings; fixing findings raises the score.
