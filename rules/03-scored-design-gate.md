# Scored Design Gate — 0–100 Quality Score Before Every Owner Presentation


## Why a number, not a checklist

A checklist produces a pass/fail per item. When seven items pass and three fail, the agent
can present with "three issues flagged." A score forces a holistic judgment: 72/100 is below
the threshold; it is not presented. The agent fixes until 80 is reached.

The score also tells the agent WHERE to spend effort. A 72 that fails on "missing states
(−20 points)" is different from a 72 that fails on "color tells (−5 points) + composition
tells (−15 points)." The number pinpoints the work.

## Three-tier gate structure

### Floor (never ships)
These findings block the presentation regardless of score. Zero exceptions.
- Contrast below WCAG 2.2 AA on any text or interactive element
- Missing focus rings on any interactive element
- No reduced-motion fallback on any animation
- An invented fact (a statistic without a source, a testimonial without attribution)
- A broken layout at 390px mobile width (overflow, clipped CTA, unreadable text)
- Domain data that is placeholder ("Feature 1," "Lorem ipsum," "User Name")

### Reflex (defaults the agent falls into — overruleable on the record)
These findings deduct points. They can be waived when there is a documented reason.
- A named slop tell from 01-slop-tell-catalog.md (−5 to −15 per tell, depending on severity)
- Missing loading state on an interactive element (−5 each)
- Missing empty state on a list or collection (−10 each)
- Missing error state on a form field (−5 each)
- Type size outside the locked scale (−5)
- Hardcoded hex value not in tokens.css (−5 per instance)
- Motion that lacks a reduced-motion fallback (−10)
- No `cursor: pointer` on a clickable element (−2 each)

A Reflex finding may be waived with: "Waived: [rule] because [specific reason]. Logged."
The waiver must be recorded in the design stamp in the ledger.

### Finish (craft detail — never blocks, always documented)
These findings are logged but do not reduce the score. They are addressed in the finish pass.
- Optical alignment that is technically correct but visually unbalanced
- Line height that is in-spec but could be more comfortable at this specific size
- Motion timing that is correct but could be more natural
- Copy that passes the voice test but could be tighter

## Score calculation

Start at 100. Deduct per Reflex finding (see amounts above). Floor findings do not deduct —
they block entirely. Finish findings do not deduct.

**Minimum to present: 80.**

The machine-readable table is the deduction list. The lines below use the same ids and the same amounts.

```json
{
  "threshold": 80,
  "floor": ["contrast", "focus", "reduced-motion", "invented-fact", "overflow-390", "placeholder"],
  "deductions": {
    "hero-three-cards": 10,
    "equal-card-grid": 10,
    "center-everything": 10,
    "uniform-radius-shadow": 5,
    "stock-gradient-hero": 15,
    "icon-title-text-trio": 10,
    "dashboard-stat-row-of-four": 5,
    "sticky-blur-nav-pill": 5,
    "missing-loading": 5,
    "missing-empty": 10,
    "missing-error": 5,
    "type-off-scale": 5,
    "hex-off-token": 5,
    "motion-no-reduced": 10,
    "cursor-pointer": 2
  }
}
```

- contrast: floor. Text or a control below the contrast floor.
- focus: floor. An interactive element with no focus indicator.
- reduced-motion: floor. Motion with no reduced-motion fallback.
- invented-fact: floor. A number with no source.
- overflow-390: floor. The page overflows at the narrow width.
- placeholder: floor. Placeholder copy such as Lorem ipsum.
- hero-three-cards: 10
- equal-card-grid: 10
- center-everything: 10
- uniform-radius-shadow: 5
- stock-gradient-hero: 15
- icon-title-text-trio: 10
- dashboard-stat-row-of-four: 5
- sticky-blur-nav-pill: 5
- missing-loading: 5
- missing-empty: 10
- missing-error: 5
- type-off-scale: 5
- hex-off-token: 5
- motion-no-reduced: 10
- cursor-pointer: 2

Below 80: the agent names the findings, fixes them, re-runs the score, and does not present
until 80 is reached. The score and the fixing loop are logged in the ledger with the
design stamp:

```
design-stamp: finish pass · surface: /portal/dashboard · score: 87/100
  floor-findings: 0
  reflex-findings: 2 (missing loading state on download button -5, missing empty state -10, fixed both)
  score-before-fix: 72 · score-after-fix: 87
  date: YYYY-MM-DD
```

## How to integrate in the design critic

The `design/design-critic` skill runs:

1. **Floor check:** check every Floor item. Any failure stops immediately — fix before scoring.
2. **Slop tell scan:** run through 01-slop-tell-catalog.md. Name every tell found.
3. **Reflex scoring:** apply deductions per Reflex finding. Sum to get the score.
4. **Score threshold:** if score < 80, name the top findings by point impact, fix them,
   re-score. Repeat until ≥80.
5. **Present with the stamp:** include the score and the finding summary in the ledger.
   Do not paste the score into the owner-facing chat.

## Application in quinsy-forge workflow

**Step 1c-identity (brand guide):** Floor check only — the brand guide is not interactive,
so most Reflex findings do not apply. Floor check: contrast in the brand colors, legibility
of type at the declared sizes, no invented facts.

**Step 1c-design-system (design system catalog):** Full score — every component in the catalog must
individually pass the Floor check, and the catalog as a whole scores.

**Step 1c-prototype (prototype):** Full score — this is the first full surface. The agent does not
present the prototype until it scores ≥80.

**Step 3 (each design ticket mock):** Full score per mock before the owner mock verdict is
requested. The mock verdict request must include the score stamp.

**Gate B, D:** The reviewer checks that every designed surface in the gate carries a
passing score stamp. A surface without a stamp or with a stamp below 80 is a gate Problem.
