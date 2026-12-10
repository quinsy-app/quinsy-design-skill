# Craft loop (per screen, no exceptions)

Screens built through the full loop pass; screens produced in batch, or generated from parameters, fail.
Gold quality cannot be batched: one screen at a time.

## Contract fields (machine-checked by `tools/phase.py`)
The contract is a comment `<!-- CONTRACT ... -->` at the top of the file with these eleven lines, each `KEY: three or more words`:
`JOB` (what the visitor does here), `ARCHETYPE` (and its full inventory), `THESIS` (the one idea this screen owns and the
category default it refuses), `FIRST-VIEWPORT` (exact composition, scale, where the primary action sits; the memory test:
after one viewport, what would they describe an hour later? a mood is not an answer), `OBJECT` (the product object this screen shows, and the fact it carries), `BEATS` (5-8 story beats),
`RECIPES` (one entry per section, `beat -> recipe -> break`, ids from `python3 tools/recipes.py list` or `own: <composition>`;
each `<section>` carries `data-beat` and `data-recipe`; method/composition.md),
`BREAKS` (3 or more deliberate grid breaks), `SPLICE` (splice-plan entries landing here), `DIAL` (extremity 0-100 and
why), `STRUCTURE` (family and why the persona picks it). A contract that reads like a mood is not decided.

## The loop
1. **CONTRACT** as an HTML comment at the top of the file, written BEFORE building:
   - the user's job on this surface in one sentence;
   - archetype and its FULL component inventory (`specs/USE-CASE-ARCHETYPES.md`, `specs/PRODUCT-TAXONOMY.md`):
     a desktop app has menubar, toolbar, navigator, work pane, inspector, statusbar; a pricing page has plans,
     comparison, what-is-included, FAQ, the path to pay;
   - surface laws and dial (`specs/SURFACE-MATRIX.md`: persuade vs operate);
   - structure family (below) and why the persona picks it;
   - which splice-plan entries land on this screen;
   - the extremity dial (0-100) the blend asks for on this surface.
2. **DRAFT**: one self-contained HTML file per screen (inline CSS from tokens.css, inline SVG icons, assets
   beside it). Shared chrome may live in `design/screens/_src/` with a small build script that inlines it; the
   delivered file stays self-contained. Tokens come from the blend; a value the blend does not have but the
   screen needs (an error colour on dark, an app edge margin) is added to tokens.css marked `derived:` with its
   reason. The archetype inventory decides WHAT is on the page; the story and the grid breaks decide HOW and in
   which order.
3. **SELF-CRITIQUE** in the contract comment, answering each with evidence:
   a. Archetype: is the FULL inventory there?
   b. Blend: would this screen be attributable to THIS blend at a glance (surface, material, controls, motion)?
   c. Extremity: at signature intensity, or safe and conventional (= fail)?
   d. Modernity: fluid type, grid, layering, scroll and micro-interactions, responsive?
   e. Originality: distinguishable from generic templates? Pricing and app screens re-thought in the blend's
      grammar (e.g. plans as tickets, dashboard as the product's own ledger), not stock layouts recoloured?
   f. States: empty, loading, error, hover, focus, selected, disabled designed, with touch equivalents?
   g. Story: do the headlines alone tell the story, does every section name its beat, does the first viewport pass the
      memory test, and does every motif trace to a product fact?
4. **REVISE** until all seven are yes and `tools/conform.py` has no hard finding (or each one carries a waiver reason).

## Render step (mandatory)
Render every revision (`python3 tools/render.py design/screens/<name>.html design/renders --action "<primary action selector>"`)
at 1440, 760 and 390 and look at each PNG; for tall pages cut slices. Then `python3 tools/conform.py design/screens/<name>.html
--surface <kind>`: it measures scroll, text floor, contrast, palette drift, accent share, void share, first-viewport action
against the blend's own files. `tools/phase.py status` treats a render or conform report older than the html as missing. Check line breaks, tracking overflow, measure, overlaps, hairlines,
clipped text. Capture after animations settle. Full-page captures draw fixed and sticky elements where the first screen
ended: check those at viewport size. A screen never rendered is never done.
**390 is where quality dies**: no overlap, no clipped text or buttons, nav affordance present, touch
alternatives for hover, no dead voids, no horizontal scroll, side margins on every section.
States: `python3 tools/render.py <page> <outdir> --motion` and capture state scenarios with Playwright.

## App screens carry the blend
An app screen is not a landing page minus the hero. It shows at least two signature devices from `designer.md` in its chrome
and controls (F07 in `rules/FLOOR.md`); a dashboard that could belong to any product fails the critic's job lens.

## Calibration pass
Compare the rendered screen with the mechanics in `specs/QUALITY-CALIBRATION.md` and write which were
applied and which gap remains.

## Distinctness
Side by side with every reference: shared palette = warning, shared palette + composition = fail.
Within the product, the screens share chrome and control language but not section skeletons.

## Structure families
Every screen names one: processional scroll (one idea per viewport), ledger/archive spine, spatial canvas,
split-screen editorial, horizontal cinema rail, tile mosaic, single-monument minimal, conversation/voice-led,
index-column, or a new one derived from the references. The persona picks it: low TEMPO -> few sections,
monumental dwell; high STRUCTURE -> strict cells or ledger; high MODALITY -> image-led full bleed; low
ASSERTION -> quiet index or archive. Screens whose section list is the standard skeleton (masthead, hero with
photo, grid, statement, footer) without a persona reason are rejects.

## Wayfinding
Orientation furniture is part of the signature, not a default. A fixed vertical rail or numbered line is
legal only where the blend genuinely demands it (ledger, archive). Test: "would my orientation element survive
in any other design?" If yes, it is furniture: replace it with something native to the blend. Restrained
blends may orient through their own grammar (folio codes, running rules, tabs).

## Lessons that hold everywhere
- Shared hue family is a trap: before building, write a 4-axis divergence plan against the nearest reference
  (composition axis, type posture, material treatment, ornament geometry).
- Controls betray a design: use the blend's control recipe everywhere.
- Self-critique alone lies: the side-by-side and the independent critic decide.
- World-building sells quality: a named brand, real names, real numbers, real dates.
- Quiet zones still carry the blend: calm bands get restrained signature dosage, never generic.
- Tokens come from the blend definition: rendered colours drifting from it are findings.
- Reveal systems need a fallback (reveal-all, capped stagger) so fast scrolling never blanks content.
- Max two uses per raster image asset (drawings generated in code may repeat as a system).

## Break the grid (the orderly tell)
Pages where every section is a tidy, centred, evenly spaced block read as machine-made. Per page, plan at
least 3 deliberate breaks and name them in the contract:
- scale jumps (one element far larger than the system suggests, bleeding off an edge);
- overlap and layering (objects crossing section borders, a card sitting on two bands);
- rhythm changes (a dense ledger next to a near-empty monument viewport; a full-bleed band after a narrow one);
- asymmetry and offset (content hung off the grid on purpose, unequal columns);
- a section that is an experience, not a layout (a scroll sequence, a step-through, a pinned scene).
Breaks follow the blend's persona (a calm blend breaks with void and scale, a loud one with collision). The
critic checks: "could this section sequence come from a template?" If yes, it is a finding.
