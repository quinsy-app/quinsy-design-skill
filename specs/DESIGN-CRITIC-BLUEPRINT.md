# Design critic blueprint (v1, DQ-14)

The design critic is a SEPARATE sub-agent instance per screen batch. It judges what the mechanical gates
cannot: contract completeness, the six-point craft loop score, primitive-law conformance per product recipe,
and avoid-set conformance. It is an EXTENSION of the mechanical chain (`hex_check`, `tokens_check`,
`design_lint`, `visual_check`, `states_check` run first and stay the gate of record) - never a replacement.
This blueprint is the full spec (the earlier `DESIGN-CRITIC.md` was a cut copy of DESIGN-PACK-SPEC.md and is archived) and the ticket text in
`99-task-list.md` is the scope. Sources this blueprint compiles: CRAFT-LOOP.md (steps 3a-3f, 3.5 distinctness,
3.6 render, 3.7 calibration), QUALITY-CALIBRATION.md (26 named mechanics + the Linear/Raycast application
standard), PERSONA.md (eight trait axes, consistency gate), DESIGNER-BRIEF.md section 9, and the shipped
`designer.md` files (58: 50 directions + 8 blends).

## 1. Instance and inputs

The critic runs in a fresh sub-agent context (Class A dispatch; the orchestrator never critiques in its own
turn). It reads exactly:

1. the screen (or the batch's files) plus its rendered shots at 1440px and 390px - a screen without render
   evidence is `blocked`, not `fail` (CRAFT-LOOP 3.6: a screen that was never rendered is never done);
2. the direction's `designer.md` (identity, locked slots, measured attributes, surface dials, component
   expectations, craft language, voice, gates, persona);
3. `definition.md` and `calibration/attributes.json` (the numbers fidelity checks against);
4. `avoid/AVOID-CATALOG.md` and the direction's own avoid set;
5. the contract header the screen must declare (archetype, primitives used, inventory checklist, dial value).

It does not read the worker's report, the orchestrator chat, or how the draft was written.

## 2. Layer 1 - contract check (binary, blocks everything else)

Fail fast, one finding per missing item:

- contract header present and complete (archetype + primitives + inventory checklist + dial value);
- file prerequisites existed BEFORE the build (card.md, definition.md, designer.md, at least one approved
  board - CRAFT-LOOP file prerequisite rule);
- render evidence at 1440px AND 390px, post-settle (no mid-animation screenshots);
- the screen's write scope and ledger context exist (dispatch recorded).

A layer-1 failure ends the review: the verdict is `fail` with the missing items, no scores are given.

## 3. Layer 2 - six-point score (the craft loop, scored)

Each of the six answers of CRAFT-LOOP step 3 becomes a criterion scored 0-5 (0 absent, 3 acceptable with a
named gap, 5 exemplary):

| # | Criterion | What the critic checks |
|---|---|---|
| S1 | Archetype | the FULL component inventory of the use case (USE-CASE-ARCHETYPES) is present; a reading sheet is not a desktop app |
| S2 | Direction | attributable to THIS direction at a glance: surface, material, ornament geometry, control language (definition.md system rules) |
| S3 | Extremity | at the direction's signature intensity per the surface dial; safe/conventional = 2 or less |
| S4 | Modernity | contemporary web grammar: fluid type, grid/flex structure, layering depth, scroll choreography, micro-interactions, responsive (390px check) |
| S5 | Originality | distinguishable from generic templates AND from every approved gold - side-by-side on the four divergence axes (composition axis, type posture, material treatment, ornament geometry); shared palette + shared composition with a gold = fail |
| S6 | States | empty/loading/error/hover/focus/selected designed, not stubbed |

**Thresholds: pass requires average >= 4.0 AND no criterion below 3.** A criterion scored below 3 produces a
revision note even when the average passes. The verdict line names the weakest two criteria first.

## 4. Layer 3 - primitive laws (per product recipe)

The screen's declared primitives (contract header) select criteria packs from PRODUCT-TAXONOMY layer 0. Each
primitive contributes its checkable laws; the recipe's dominant primitive breaks conflicts:

| Primitive | Criteria the critic checks |
|---|---|
| CAPTURE | capture reachable in <= 2 taps; chrome auto-hides during capture; permission/quality states first-class |
| TRACK | passive capture offered over manual entry; correction flows exist; no shame mechanics on streaks |
| VISUALIZE | trend answers over single numbers; time-range controls first; charts explain, not decorate |
| GUIDE | question-shaped structure; steps and checklists; update stamps and sources visible |
| COMMUNICATE | thread clarity; read/presence states; notification triage |
| CONSUME MEDIA | immersion first, chrome auto-hides; resume position; queue present |
| READ | typographic measure holds; TOC/progress; annotation or margin affordance |
| CREATE/EDIT | undo is sacred; keyboard-first; zoom/pan fluidity; non-destructive by default |
| TRANSACT | clarity over delight; totals always visible; confirm ceremony before spend; dispute path |
| LIST/MARKET | search-as-homepage honored; filter grammar consistent; quality signals and compare present |
| BOOK/SCHEDULE | availability truth; slot picker states; hold timers where relevant |
| MANAGE | filter bar; bulk actions; state flows visible; SLA/aging indicators |
| ADMIN/CONFIGURE | grouped settings; validation states; audit log; danger zones separated |
| AUTOMATE | trigger-condition-action legible; dry-run offered; run log visible |
| LEARN | curriculum spine; progress persists; retrieval practice present |
| NAVIGATE | map-first where spatial; live positions; offline state |
| COMMUNICATE ASYNC | announcement hierarchy; read states; scheduling control |
| IDENTITY/PROFILE | identity consistency; privacy dials; activity vs self view |

A screen claiming a primitive it does not serve (per the recipe's dominant primitive) is a layer-3 fail: the
inventory, not the label, decides.

## 5. Layer 4 - avoid, calibration floor, persona consistency

1. **Avoid scan:** run the direction's avoid markers and `avoid/AVOID-CATALOG.md` against the screen. The
   question is "is it TYPICAL?" - typical = fail.
2. **Calibration floor (QUALITY-CALIBRATION):** the named mechanics are the MINIMUM bar, checked where the
   surface applies them: confident void (density earned only where information lives), kicker + statement +
   action hierarchy, restrained control set (one filled + one outlined), statement + continuation type,
   real app UI at pixel fidelity for webapp demos (complete micro-copy, timestamps, chips - nothing
   schematic; Things/Harvest/Linear standard), feature cards as the app's own visual objects, keyboard
   affordances visible, honest consent/error craft. For each the critic states applied / not applicable /
   gap remaining (3.7 calibration pass output).
3. **Persona consistency (PERSONA.md):** the screen must agree with the persona prose and trait numbers -
   TEMPO compiles to motion durations, EXPRESSION to ornament/extremity, FORMALITY/WARMTH to copy tone,
   STRUCTURE to grid strictness, ASSERTION to claim size, MODALITY to image-vs-type density, DEPTH to
   explanation completeness. A "leise, introvertiert" persona with 0.3s springs and neon glow fails here.
   Blend personas are judged against the blend's own written prose portrait, never the parent's.

## 6. Verdict and retries

Output (ledger line + verdict file under `design/critic/`):

```
design-critic: <page> | verdict: pass|fail|blocked | score: <avg> (min <lowest>) | layers: 1 2 3 4
```

- `pass` - all four layers green; the screen may reach owner review.
- `fail` - layer 2/3/4 findings with concrete revision notes (file, region, what to change); the notes name
  the weakest criteria and the specific mechanic or law, never "polish it".
- `blocked` - layer 1 incomplete or render evidence missing; nothing is scored.

Retries: the designer gets at most 2 automatic revision rounds per screen. After the second failed verdict
the batch escalates to the owner with both verdict files attached - no third automatic attempt.

## 7. Activation flag and validation protocol

The critic ships BEHIND A FLAG (`design_critic: on` in the design contract / `forge.config.md`; default off).
Production activation requires a recorded validation run:

| Fixture | Expected verdict |
|---|---|
| `directions/example-pack/ui-reference.html` | pass (S2/S3/S5 at 4+) |
| `directions/example-pack/ui-reference.html` | pass |
| `blends/example-pack/ui-reference.html` | pass |
| `avoid/slop-generic-01.html` | fail - the avoid scan and S5 must reject it |

The validation run also records the noise band: the three golds are scored twice (two fresh critic
instances); both passes must agree within one point on every criterion, else the rubric is recalibrated
before activation. Evidence lands in the implementing branch's evidence folder. Until the run is green, the
mechanical gates alone decide, and no screen is withheld from owner review by the critic.

## 8. Boundaries

- The critic never edits the draft, never re-renders, never sets tokens.
- It never replaces a mechanical gate: a failing `visual_check`/`tokens_check`/`states_check` is a gate
  failure regardless of the critic's verdict.
- Its criteria come only from the files in section 1 - it does not import taste from the orchestrator chat.
- Owner reviews stay in command: the critic filters what reaches the owner; the owner still keeps or drops.
