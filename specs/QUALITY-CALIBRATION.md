# Quality calibration - learned from best-in-class live sites (2026-11-23)
Sources reviewed live at 1440px: Jaeger-LeCoultre (luxury), Royal Opera House (opera/events), Blue Note (label),
Stripe, Attio, Figma, Apple, Shopify (SaaS/product), SpaceX (console-adjacent). NOT for copying - for
understanding the mechanics that make UI feel expensive/professional. These are the MINIMUM bar every
ui-reference and pack demo must meet before the craft-loop is even reviewable.

## The ten mechanics (extracted)
1. FULL-BLEED CINEMATIC HERO WITH REAL PRODUCTION VALUE. JLC: dark macro video of the product in use, light
   shaping the object. Hero imagery is never a flat placeholder - it is lit, composed, art-directed.
2. HEADLINE HIERARCHY = KICKER + STATEMENT + ACTION. Small tracked uppercase kicker (where each discovery leads
   to the next), huge statement (TIME, UNLOCKED), one flat action button. Left-bottom aligned over imagery.
3. OVERSIZED TRACKED SECTION TITLES. "THE COLLECTIONS" - tracked uppercase section headers at display size,
   with a text link beside (SEE ALL WATCHES >). Sections announce themselves.
4. HORIZONTAL PRODUCT RAILS with generous imagery. Collections as a scrolling rail of large product shots -
   products shown in context (wrist), not white-cube floats.
5. BENTO MOSAIC WITH REAL UI INSIDE (Stripe). Feature cards contain actual product screenshots/components at
   true fidelity - the card IS a product demo. Gradient backdrops tuned to brand, grid lines as texture.
6. STATEMENT + CONTINUATION TYPE (Attio/Figma). Giant headline where the first sentence is solid ink and the
   continuation is muted gray - hierarchy through color within the same type block. Black-on-white discipline,
   no decoration - the type IS the design (Figma: bold statement + muted continuation over soft-tinted product
   panels with small captions like "Mobile / Exhibition").
7. EVENT CARD SYSTEM (ROH). Imagery top, category eyebrow, bold title, italic work titles inline in body,
   concrete dates in copy, dual buttons (filled + outlined), carousel arrows. Every event identical rhythm.
8. RESTRAINED CONTROL SET (Apple/JLC). One filled pill/square + one outlined ghost, always the same two,
   centered or left-bottom; nothing else competes. Nav stays quiet and consistent.
9. DATE/CONTEXT TYPER (SpaceX). Mono/mono-spaced kicker line (dates, flight numbers) above a huge condensed
   headline - context typed as data, not prose. Single bordered action.
10. CONFIDENT VOID. Every one of these sites leaves enormous empty space around the key statement. The empty
    area is what makes the content feel expensive. Density is earned only where information lives.

## What this means for our directions (audit implications)
- ALL directions, even "editorial/print" ones, need the modern web mechanics above as the BONES (modernity
  baseline already says this - now with named patterns).
- example-pack: JLC is the direct benchmark. Our gaps: hero imagery art-direction (we use one embedded
  asset where JLC shapes light across a full video), section titles need tracked-caps display treatment,
  collection rail should scroll horizontally with context shots, product photography must be in-context.
- example-pack: ROH is the benchmark. Our gaps: event cards need the full rhythm (eyebrow/title/italic work/
  dates/dual buttons) - we have acts but lighter; the season should read as a season (dates in copy).
- example-pack: Blue Note is the benchmark. Our gaps: their identity is image+typography courage
  (full-bleed artist portrait, giant tracked caps over it); our duotone panel is a placeholder for a real
  artist image treatment; news cards with big statement copy + read-more rhythm.
- example-pack/midnight: SpaceX is the benchmark (mono context typer, condensed giant headline, one bordered
  action).

## Rule
Every ui-reference/demo now requires a CALIBRATION PASS (new loop step 3.7): compare against the 2 nearest
best-in-class sites above (or better ones) and state in the contract header which mechanics were applied and
which quality gap remains. A screen that is "good for us" but visibly below the live benchmark is not done.

## Batch 2 additions (Google Store, Nike, Asana; blocked: Cartier/Hermes/LV/Dior/Gucci/Monday - bot walls)
11. SOFT-TINTED PRODUCT PANELS (Google Store, Figma). Products sit on large rounded panels tinted in a product
    colorway - the panel color IS the product story. Captions typed like labels ("Mobile / Exhibition").
12. DARK BAND + SINGLE PILL (Google Store). Dark fullbleed band, short human claim ("Exklusive Angebote, die
    begeistern."), one soft pill CTA. Rhythm: dark band -> light card section -> dark band.
13. INLINE UNDERLINED LINK SENTENCES (Shopify). Body copy where key phrases are underlined links inside the
    sentence ("Produkte dort platzieren, wo Kaeuferinnen scrollen, suchen und einkaufen") - navigation woven
    into prose, not button rows.
14. MOTION-BLUR HERO (Nike). Hero imagery with movement/energy blur + eyebrow + giant condensed caps centered.
15. STATEMENT + RIGHT-COLUMN CONTINUATION (Asana). Headline left, muted explanation paragraph right-aligned
    column, then full-width feature accordion ("Multiplayer") - features as expandable statements.
16. CONFIDENT 404/ERROR PAGES (JLC/Attio/monday). Even error states are art-directed with product imagery and
    tone - errors are part of the brand surface.

## Audit deltas for our approved golds (to apply in next craft pass)
- example-pack: ADD tracked-caps display section titles with "SEE ALL >" links (JLC); convert collection grid
  to horizontal rail with context imagery (watch on wrist, in light); strengthen hero imagery art-direction
  (light shaping the object, not just framed photo); keep everything else.
- example-pack: ADD full event-card rhythm to the acts (category eyebrow, bold title, ITALIC work titles in
  copy, concrete dates, dual buttons filled+outlined) - ROH pattern; consider carousel arrows for acts.
- example-pack: BOLD the statement typography over imagery (Blue Note uses full-bleed artist portraits
  with giant tracked caps over them); our duotone panel stays as brand device but one real artist-image
  treatment (duotone-processed) should appear; news cards with statement copy + read-more rhythm.
- ALL: confident void is the cheapest quality lift - re-check every section against "is this density earned?".

## Batch 3 additions (Things, Todoist, Harvest, Check24; spline/pen.dev partially loaded)
17. REAL APP UI AT PIXEL FIDELITY (Things). Productivity sites show their actual app UI inside device frames -
    sidebar, checklist rows with due-date chips, tags, checkboxes, section groupings - complete and believable
    down to micro-copy ("9:30 AM Coffee with Alex"). Nothing lorem, nothing schematic.
18. CENTERED ICON HERO + STATEMENT + LOGO MARK (Things). App icon centered, "Simply Powerful" + colored logo
    mark inline in the headline, one calm paragraph, single text link "See features >".
19. FEATURE CARDS AS UI FRAGMENTS + FLOATING CURSOR (Harvest). Each feature card contains a REAL UI fragment
    (rate table, bar chart with +32%, estimate table with status chips) AND a floating cursor affordance -
    showing the interaction, not describing it. Toast/alert fragments (budget alert) included.
20. SERIF DISPLAY IN SAAS (Harvest). "Everything connects, so your business runs more smoothly" - a large serif
    display headline over warm cream, three feature cards below. Warm neutrals + product-UI fragments is a
    proven productivity look (directly relevant to our example-pack/paper directions).
21. TRANSACTION PORTAL DENSITY (Check24). Comparison/product cards with promo badges and prices on dark tiles;
    compact, scannable, offer-first. The ecommerce-compact density variant benchmark.
22. HONEST COOKIE/CONSENT CRAFT (all). Even consent banners on these sites are typographically clean and
    brand-consistent - consent surfaces are part of the design, not an afterthought.

## Productivity reference standard (for our webapp/productivity reference work)
The bar for a productivity ui-reference/demo: Things' app-UI fidelity + Harvest's feature-fragment cards +
floating cursor affordances + serif-or-system statement headline + warm neutrals. Our packs' webapp/desktop
demos must reach THIS level of component believability - every row, chip, checkbox and micro-copy typed and
complete, cursor affordances showing interaction, nothing schematic.

## Batch 4 additions (Unanim Studio, Carter Ogunsola portfolio)
23. GIANT GROTESK STATEMENT + FLOATING PILL MENU (Unanim). Full-width grotesk statement headline across the
    whole viewport, navigation as a FLOATING PILL BAR at the bottom edge (Menu ... Homepage chip) - chrome
    detached from the page edge. Muted manifesto paragraphs in a right-offset column.
24. SPATIAL CANVAS PORTFOLIO (Carter Ogunsola). Projects as objects on a dark noise canvas: floating 3D tiles,
    project index numbering (No.01/17) with tag chips (W/CLAY, 2026), view-project chip. The page feels like a
    desk, not a document.
25. PRESENCE LAYER AS CRAFT (Carter Ogunsola). Live multiplayer mechanics on a marketing site: name-tagged
    cursors ("warm fox"), "someone joined / 148 online" feed, performance HUD (UT/FPS/LCP) displayed as part
    of the design. Presence makes a static site feel alive - directly applicable to social/community archetypes
    and to OUR studio shell (agent presence could be rendered the same way).
26. CORNER-BRACKET MONOGRAM + VERTICAL LOGO. Identity marks as corner brackets with initials, or vertical
    rotated type pinned to an edge - small, cheap, distinctive.

## Where these apply in our system
- Mechanic 25 (presence layer) = the craft reference for social/community archetypes AND for the forge shell's
  agent-presence display (agents working on a user project could appear exactly like this).
- Mechanic 23 (floating pill menu) = a layout-system component for directions that want chrome-off-edge.
- Mechanic 24 = the portfolio archetype layout: spatial canvas, index numbering, tiles.

## APPLICATION DESIGN section (Linear, Raycast - the desktop/webapp calibration, 2026-11-23)
This section is the standard for EVERY pack's webapp/desktop demo and the forge shell itself.

### Linear (the app-UI gold standard)
A1. REAL APP UI EMBEDDED ON MARKETING at pixel fidelity: navigator tree with workspace groups + favorites,
    issue detail with inline code chips (`vehicle_state`), ACTIVITY FEED with bot avatars + timestamps
    ("Linear created the issue via Slack on behalf of Karri - 2min ago"), status chips ("In Review 3"),
    comment threads with author + time. Nothing schematic - complete micro-copy everywhere.
A2. AGENTS AS FIRST-CLASS CITIZENS: sidebar items "Agent tasks", "Agent Insights"; feature line "Powered by
    agents. From drafting PRDs to pushing PRs." - the app narrative INCLUDES its agents in the IA.
    (Direct template for the forge shell: our agents need the same visible citizenship.)
A3. THREE-COLUMN HAIRLINE GRID features with line-art isometric illustrations (wireframe cubes/stairs in
    thin strokes) + short bold label + two-line muted explanation.
A4. STATEMENT + RIGHT-COLUMN CONTINUATION as the repeating section pattern ("Intake and integrations" left,
    muted explanation right, "Learn more ->").
A5. FEATURE INDEX with + expanders instead of dense links.
A6. EMBEDDED CODE UI: diff panels with real file paths (kinetic-ios/src/...), syntax highlighting, side-by-side
    panes.

### Raycast (features as objects)
A7. FEATURES DEMONSTRATED THROUGH THE APP'S OWN VISUAL OBJECTS: feature cards rendered AS KEYCAPS (icon + bold
    word + muted sentence: "Fast. Think in milliseconds." / "Ergonomic. Keyboard First." / "Reliable. 99.8%
    crash-free rate."). The card material = the product's material.
A8. MONO TYPE AS BRAND VOICE: body/captions in monospace ("macOS Tahoe and Apple Silicon required",
    "Install via Homebrew | Download V1") - the console IS the identity.
A9. ONE BRAND MOMENT: a single red diagonal gradient field; everything else stays near-black discipline.
A10. KEYBOARD-FIRST SIGNALLING: esc keycap floating in the hero, shortcuts always visible.

## Application design rules for our packs (mandatory for webapp/desktop demos)
1. App UI demos must be complete to the last micro-copy (activity feeds, timestamps, avatars, chips, counters).
2. Feature sections on marketing pages embed the app's real UI, not illustrations of it.
3. Feature cards use the app's own visual objects as their material (direction-specific: keycaps for console,
   paper slips for silence, press cards for blue-note).
4. Agents are presented as first-class citizens in app IA and marketing copy.
5. Statement + right-column continuation is the default section pattern; hairline 3-col grid for feature sets.
6. Keyboard affordances visible at all times (shortcuts, palette hints, esc affordances).
