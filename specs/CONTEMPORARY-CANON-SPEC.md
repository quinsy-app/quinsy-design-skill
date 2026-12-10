# CONTEMPORARY CANON SPEC (L0) — v0.1.0
The shared, versioned contemporary baseline for ALL canon-first design packs.
Source of truth: QUALITY-CALIBRATION.md (mechanics extracted live from Stripe, Attio,
Apple, Shopify, SpaceX, Figma, ROH, JLC, Blue Note) + SURFACE-MATRIX.md.
L0 is ONE system, versioned independently of packs; packs inherit it and add L1
(archetype) + L2 splice (20% DNA, section 11). A pack may never override L0 except through a
documented splice entry.

## 1. RESTRAINT LAW (the canon's first rule)
The benchmark look is defined by what it REFUSES: no gratuitous gradients, no AI-slop
rainbows, no oversized shadows, max ONE accent idea per surface, near-monochrome fields
with one disciplined accent (Stripe blue, Apple grey/white, SpaceX black). Accent share
<=8% of surface area (measured). If a reviewer can name the accent system in 5 seconds,
it is within law; if the accent is the first thing they see, it is not.

## 2. TYPE SYSTEM (L0 scale, one per canon)
- Display: -2%..+2% tracking, weights 500-700, clamp(2.5rem, 6vw, 5.5rem) hero,
  clamp(1.75rem, 3.5vw, 3rem) section heads. NEVER display faces from DNA at L0
  (DNA display treatments only via L2 splice in hero numerals/wordmark).
- Body: 16-18px, 1.6 line-height, 60-75ch measure, neutral grotesk/serif per archetype.
- Data/mono voice (SpaceX/macOS pattern, A8): captions, console, prices in mono.
- Scale: 1.25 ratio, 6 steps (12/14/16/20/25/31+).

## 3. SPACING + LAYOUT GRAMMAR
- 4px base grid; section padding clamp(4rem, 10vw, 9rem); container 1120-1200px;
  gutters 24px desktop / 16px mobile.
- Content-first heroes: headline + sub + primary CTA + product evidence (real UI
  screenshot or clean render) above the fold - never abstract art as hero (Apple:
  product IS the hero).
- Bento mosaic with REAL UI INSIDE (mechanic 5): feature cards show functioning
  product surfaces, not illustrations.
- Section rhythm: LOUD/CALM alternation capped at 2 loud moments per page; social
  proof band; CTA band with the restrained control set (mechanic 8: ONE filled + ONE
  ghost control, same two everywhere).
- Nav: single bar 64-72px, 5-7 items max, one filled CTA; footer 4-column link grid.
- App-shell grammar (dashboard/list/settings/detail): ledger/workbench - dense tables,
  40-44px rows, sticky headers, side rail 220-260px or top tab nav; equivalent of
  Stripe Dashboard, not of a console.

## 4. COLOR + SURFACES
- Near-monochrome fields: one background family (white/near-white light or #0a0a0a
  dark), one ink family, ONE accent (taken from the blend; no default hue),
  semantic colors reserved for meaning. Surfaces separate by elevation/tone, not by
  hue. Borders 1px at 8-12% ink; radius 8-12px (or 0 if the splice declares it).
- Dark mode: true dark first-class, not inverted light.

## 5. STATES + BEHAVIOR (non-negotiable, every surface)
- Full state discipline: hover (transform+elevation <=4px, 150-200ms), focus-visible
  ring 2px accent, active, disabled (50% + not-allowed), loading skeletons (NOT
  spinners), empty (designed void + one action), error (role=alert, inline + summary),
  success (toast or inline seal, auto-dismiss).
- Motion budget: 150-400ms, ease-out, no springs, reduced-motion kill switch.
  44px touch targets, mobile nav <=640px as sheet/drawer.

## 6. THE SPLICE CONTRACT (L2, the 20%)
A pack's splice is a DECLARED LIST of 3-6 DNA entries (from directions/blends/kernel),
each: {source, surface(s), treatment}. Splice surface treatments may include: display
type treatment in hero numerals, ornament/hairline language, material moment, motion
accent, wayfinding idea. Splice may NOT change: L0 scale, spacing law, restraint law,
state discipline, component anatomy. Pack distinctness = splice alone.
Documented in pack.yaml as `splice:` entries; pack_check validates presence (3-6) and
that non-splice surfaces read canon-pure.

## 7. GATES
- BENCHMARK CREDIBILITY (new critic axis): "would this screen sit without explanation
  on stripe.com / apple.com?" - scored; below 4.0 = reject.
- SPLICE FINDABILITY: reviewer must find the DNA in about 20% of decisions - more means
  the pack is a themed design, not a canon pack.
- L0 CONFORMANCE: pack_check validates scale/spacing/state tokens against this spec.

## 8. STATUS
- v0.1.0: this spec, built from QUALITY-CALIBRATION.md mechanics. Next: live reference
  calibration runs (Stripe/Apple/Attio fresh) to fill the L0 token file
  (canon/canon-tokens.css) and the per-archetype grammar sheets.
- Existing 10 merge packs: re-issue as canon packs (their DNA re-declared as splices).

## 9. KERNEL-FIRST HIERARCHY (owner, 2026-11-24)
The DNA splice anchors to the DEEPEST layer, not arbitrary direction elements:
1. KERNEL IMAGES = the absolute basis of what the direction IS (the root vector).
2. DIRECTIONS/BLENDS = the first codification of that kernel (type, color, spacing,
   and to a degree layout).
3. CANON MERGE = the convergence with current trends; the codification layers (L0)
   define Type/Color/Spacing and partly Layout.
Rule: a splice entry must trace to a KERNEL vector (via its direction/blend), and the
kernel's aesthetic truth must survive the canon merge - otherwise it is decoration.

## 10. ITERATION SCOPE (owner, 2026-11-24)
Canon-pack iterations run on TWO packs at a time, never 10. Wave 1 vector:
- example-pack (console/instrument splice -> SpaceX/Linear-class credibility)
- example-pack (restrained editorial splice -> Stripe/Attio-class credibility)
These two cover the archetypes SaaS/product + marketing/editorial. Remaining 8 packs
re-issue only after the 2-pack loop is proven.

## 11. SPLICE RATIO CORRECTION (owner, 2026-11-24): 20% DNA / 80% canon
Iteration 1 revealed the trap: at 5-8% splice the packs read as the generic AI template
(content-first hero + bento + app shell = what every generated site looks like today).
CORRECTION:
- Ratio: 20% kernel/direction/blend influence, 80% canon (was 10/90).
- The SPLICE must be findable AT FIRST GLANCE, not on inspection: kernel discipline
  shapes at least one full SECTION treatment (not just micro-details) - e.g. a material
  band, a display-type moment, a signature control set, a wayfinding idea.
- The canon skeleton (spacing, type scale, states, restraint) still owns the bones -
  20% is surface treatment density, not layout takeover.
- Anti-slop test (new): if a reviewer can name the generator ("looks like AI made
  this"), the splice is too weak. The pack must answer "why this and not the default?"
- splice.md gains a RATIO section: named visual share of splice decisions per surface.

## 12. CONTROL REALISM LAW (owner, 2026-11-24)
Buttons and controls are TYPOGRAPHIC/GEOMETRIC primitives - never object-form.
A button may carry decoration (border, tone, icon) but must NEVER look like a physical
object (plaque, plate, leaf, flower, stamp, sticker, ribbon) - that is 2010 skeuomorphism
and reads as slop in every benchmark. Exceptions ONLY on explicit user request, and then
as a declared splice entry with weight. Iteration-2 finding: example-pack's riveted
brass-plate button broke this law; example-pack iteration 2 under-delivered on the splice
(not much better than v1). Canon iteration 3 vector: controls canon-pure, kernel stays
in section treatments (wayfinding, material moments) - never in control anatomy.

## 13. LIGHTNESS + MEDIA RHYTHM (owner, 2026-11-24) - folded into EXISTING mechanics
No new axes, no new gates. Four refinements:
1. FULL-PAGE CAPTURE: the measurement harness and all critics capture the ENTIRE page
   (full-page screenshot), not the viewport - the visual check must see the whole flow.
2. VOID RHYTHM: tools/conform.py (C08, C09) measures void; per-section void is read from the sliced renders (mean + std-dev
   of section whitespace) - lightness is uneven whitespace, not a high global void.
3. SECTION SCALE RHYTHM (L0): section paddings scale as a function of the direction's
   existing axes - high EXPRESSION/high TEMPO widen the spacing alternation. A formula
   in the L0 spec, no per-pack judgment.
4. MEDIA SLOTS (definition field): every section declares a media slot type -
   `mood` (full-bleed brand/mood imagery), `detail` (small precise product media),
   or `none` - distributed by the EXPRESSION axis (high expression earns a mood slot;
   one playful eye-catcher moment is ALLOWED when definition permits). The craft loop
   places media through these slots; the critic checks target vs. rendered.

## 14. CLASS LAYOUT REGIMES (owner, 2026-11-24)
The layout definitions (LAYOUT-ASSIGNMENTS.md, layout catalog) apply DIFFERENTLY per
class regime:
- **FREE-RHYTHM regime** (brand/marketing website, news, blog, event/campaign):
  layout creativity IS the experience - scroll rhythm, unusual section dimensions,
  large media, editorial pacing. Layout catalog applies as VOCABULARY; the class
  baseline's low STRUCTURE-rigidity + high EXPRESSION license it. Goal: konsumieren
  und erleben (lesen, scrollen, schmecken).
- **CONVENTION-FIRST regime** (webapp/SaaS, CRM, knowledge management, productivity,
  portals/comparison, ecommerce/marketplace, dashboards, trading, desktop/mobile app,
  dev tools): simple usability and learned mechanics FIRST - app shell grammar
  (nav/status/header, content/work surface, settings), standard placement of core
  components (nav top/left, actions top-right, filters left/top, tables/lists center),
  information architecture must be PREDICTABLE. Layout creativity only WITHIN the work
  surface (a report, a board view), never in the chrome.
- Every class in CLASS-BASELINE-EXAMPLES.md declares its regime. A pack inherits the
  regime with the class baseline; the direction's layout grammar applies WITHIN the
  regime's freedom (free-rhythm: everywhere; convention-first: only inside the work
  surface). Media slots + void rhythm (section 13) apply to both, with FREE-RHYTHM
  earning larger mood slots.

## 15. PALETTE CARDS (color-tuple library UX, owner, 2026-11-24)
The curated color-tuple library becomes visual palette cards for Door B:
- Construction: OKLCH (perceptually uniform), harmony scheme labeled (complementary/
  analogous/triadic/monochromatic), shares per the 60-30-10 pattern (already our
  share system), contrast-validated (text 4.5:1, UI 3:1), dark+light pairs derived.
- Card anatomy: swatch strip in TRUE shares + scheme label + MINI-UI PREVIEW (the same
  section snippet rendered in the palette, dark+light) + contrast checkmarks.
- 3-color derivation: user gives field/ink/accent -> Radix-style 12-step scales +
  semantic colors auto-derived -> full system.
- Sources: existing color-tuples from the library (color-ice-clinical etc.) formatted
  as cards; user-brand palettes become new cards over time.

## 16. ICON LANGUAGE (owner, 2026-11-24)
Packs ship with an open-source SVG icon language - Lucide (ISC, already in
THIRD-PARTY-NOTICES) is the default set. Rules (from the adopted skill analysis):
- ONE set per pack, never mixed libraries on one surface.
- Stroke matches adjacent text weight: 1.5px @ regular(400), 2px @ semibold(600).
- One SVG per icon, recolored via currentColor per state - no per-state assets.
- Outline default, fill only for active states.
- Icons at render size (16/20/24 native grids), recognizable at smallest size.
- Icons enrich: nav, status, actions, categories - never emoji.
- Pro/Free: same icon set; icon DENSITY may differ (Pro packs may use more
  informational icons in dense surfaces).
