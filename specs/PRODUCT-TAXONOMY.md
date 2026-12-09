# Product taxonomy - archetypes, axes, best practices (v2)
## Layer 0: FUNCTIONAL PRIMITIVES (the real building blocks - products are compositions of these)
Products are not atomic. A camera app IS a tool with one primitive; a fitness app is a COMPOSITION. The
primitives carry the UX laws; named products are recipes over them.

| primitive | core job | UX laws / best practices | key components |
|---|---|---|---|
| CAPTURE (tool) | record a moment/state with minimum friction | capture in <=2 taps; chrome auto-hides; last-result peek; permission/quality states first-class | viewfinder, shutter affordance, mode dial, roll strip |
| TRACK (input) | log states/events with near-zero recurring cost | passive capture > manual entry; streaks without shame; correction flows; data-privacy ceremony | quick-log, sensor bindings, history strip |
| VISUALIZE (insight) | make collected data answerable | trend over single numbers; time-range first; forgiving baselines; explain, don't decorate | KPI row, line/bar/donut grammar, sparklines, ranges |
| GUIDE (ratgeber) | lead to a completed task or better decision | question-shaped structure, steps, checklists, update stamps (trust), sources | step blocks, checklists, fact boxes, sticky TOC |
| COMMUNICATE | exchange messages/presence reliably | thread clarity, read/presence states, media in-line, notification triage | thread list, composer, presence, inbox |
| CONSUME MEDIA | deliver attention to content | immersion first, chrome auto-hide, resume everywhere, queue | player, queue, chapters, transcript |
| READ | longform text with orientation | typographic measure, TOC/progress, annotation, recency/update stamps | article body, TOC, margin notes |
| CREATE/EDIT (tool) | precision manipulation of artifacts | non-destructive, undo as religion, keyboard-first, zoom/pan fluidity | canvas, tool rail, layers, inspector |
| TRANSACT | exchange money/goods with confidence | clarity over delight; confirm ceremonies; totals always visible; dispute paths | cart, checkout steps, receipts, trust badges |
| LIST/MARKET | match supply and demand | search-as-homepage, filter grammar, quality signals, compare | listing grid, filters, PDP, reviews |
| BOOK/SCHEDULE | resolve time/space conflicts | availability truth, slot pickers, hold timers, calendars | calendar picker, seat map, timeline |
| MANAGE (ops) | move queues of items through states | filter bar, bulk actions, state flows, SLA/aging indicators, detail drawer | queue table, drawer, status chips, activity feed |
| ADMIN/CONFIGURE | control a system safely | grouped settings, validation, audit log, roles, danger zones | forms, audit log, permission matrix |
| AUTOMATE | define rules that act for the user | trigger->condition->action clarity, dry-run, visible runs log | rule builder, run log |
| LEARN | build skill over sessions | curriculum spine, progress persistence, retrieval practice | lesson player, progress, quiz states |
| NAVIGATE (spatial) | answer where/when in space | map-first, live positions, offline, layers | map, cards over map, layers control |
| COMMUNICATE ASYNC (broadcast) | one-to-many updates with reach control | announcement hierarchy, read states, scheduling | composer, audience picker, feed |
| IDENTITY/PROFILE | represent self, control visibility | identity consistency, privacy dials, activity vs. self view | profile, privacy dials, activity log |

## Layer 1: PRODUCT RECIPES (compositions - the old "archetypes" become recipes)
A product = 2-5 primitives + a surface + a content mode + a user mode. Examples:
- Camera app = CAPTURE (single-primitive tool)
- Fitness app = TRACK + VISUALIZE + GUIDE (+ COMMUNICATE if social features)
- Social network = COMMUNICATE + CONSUME MEDIA + IDENTITY (+ LIST/MARKET for discovery)
- News portal = READ + COMMUNICATE ASYNC (editorial broadcast); magazine = READ with high art direction
- E-commerce shop = LIST/MARKET + TRANSACT; marketplace adds MANAGE (seller side) + reviews
- Banking = TRACK + TRANSACT + VISUALIZE (calm by law)
- Analytics/BI = VISUALIZE + MANAGE(export) ; Admin console = ADMIN/CONFIGURE + MANAGE
- Meditation app = CONSUME MEDIA + GUIDE + TRACK (gentle)
- Travel planner = NAVIGATE + BOOK/SCHEDULE + READ

RULES:
- UX laws live on the PRIMITIVE, not the product. A fitness app's charts obey VISUALIZE laws, its onboarding
  obeys GUIDE laws - no matter the product name.
- Recipes inherit the union of their primitives' laws; conflicts resolve by the DOMINANT primitive (fitness:
  TRACK dominates, GUIDE subordinate; banking: TRANSACT dominates, VISUALIZE subordinate -> calm wins).
- The five axes (surface, screen type, content mode, user mode) apply per recipe as before.
- Pack demos and user projects are composed from primitive component inventories - that is what makes the
  vocabulary reusable across thousands of products.

The knowledge layer between SURFACE and DIRECTION. A user project is located on FIVE AXES; each cell inherits
proven UX laws. Packs compose demos from these archetypes; the direction colors them.

## The five axes
1. PRODUCT ARCHETYPE - what the user does (capture, consume, socialize, transact, work, train, learn...)
2. SURFACE - desktop app / webapp-portal / browser-web / mobile / tablet / kiosk / watch
3. SCREEN TYPE - the page/screen within the product (feed, dashboard, editor, PDP, onboarding, auth...)
4. CONTENT MODE - storytelling brand / magazine-editorial / blog / guide (Ratgeber) / docs / UGC feed
5. USER MODE - browsing (discovery) vs consuming (attention) vs working (throughput) vs transacting (confidence)

## Layer 2: FAMILY CATALOG (reference examples of recipes per family - core job - best practices - key components - density)

### A. CREATE & CAPTURE
- CAMERA app: capture the moment in <=2 taps - gesture shutter, minimal chrome that auto-hides, gallery peek, permission states. Components: viewfinder, mode dial, roll strip, flash/zoom affordances. Density: zero. Surfaces: mobile first.
- CREATIVE TOOL (editor/compositor): precision manipulation - non-destructive layers, undo as religion, zoom/pan fluidity, keyboard-first. Components: canvas, tool rail, layers panel, inspector, timeline. Density: high, dark by tradition. Surfaces: desktop, tablet+pen.
- AUDIO/MUSIC production: see techno desktop demo (signal path, meters, inspector).

### B. CONSUME
- NEWS PORTAL: scan headlines fast - front page hierarchy (lead/secondary/teaser), recency stamps, sections, paywall states. Components: masthead, teaser cards, live tickers, article page w/ reading progress. Density: medium-high. Extremity: low (trust first), direction in masthead/typography.
- MAGAZINE (editorial): curated rhythm, longform - strong art direction, generous grids, pull quotes, issue logic. Components: cover flow, feature spread, bylines. Density: low-medium. Extremity: high in art direction. Direction is nearly 1:1 here.
- BLOG: personal continuity - archive, tags, reading time, comments off by default. Density: low. One column.
- GUIDE (Ratgeber): task-completion content - question-shaped H2s, step blocks, checklists, fact boxes, update stamps (trust!), TOC sticky. Density: medium. SEO structure is part of UX.
- DOCS: precision reference - sticky TOC, code blocks with copy, version switcher, search-first. Density: medium.
- VIDEO/MUSIC playback: immersion - player chrome auto-hide, queue, continue-watching, offline states. Density: zero during playback.
- PODCAST/AUDIO: commute-grade - resume everywhere, speed control, chapters, transcript sync.

### C. SOCIAL & COMMUNITY
- SOCIAL NETWORK feed: attention economy - infinite feed, composer, reactions, notifications triage, profile identity, algorithmic vs chronological toggles. Components: feed card system, story rail, comment threads, DM inbox. Density: medium. Motion: playful but fast.
- MESSENGING: reliability + read states - thread list, composer, media, presence, encryption badges. Density: medium.
- COMMUNITY/FORUM: threaded discourse - upvote/sort logic, flair, mod tools, wiki-ish longposts. Density: medium.

### D. TRANSACTION
- STORE/SHOP: browse-to-buy trust - category nav, listing w/ filters+sort, PDP (gallery, variants, price/stock, trust badges), cart, checkout steps, express pay. Density: brand-dependent (airy<->compact flag).
- MARKETPLACE (two-sided): supply AND demand UX - search-as-homepage, listing quality signals, seller profiles, reviews as system, safe payments, dispute flows. Density: compact-scannable. Trust surfaces everywhere.
- BOOKING/RESERVATION: availability truth - calendar/time-slot pickers, seat maps, price calendars, hold timers. Density: medium.
- FOOD/DELIVERY: craving speed - visual-first menus, cart math clarity, live tracking, reorder one-tap. Density: visual-compact.
- FINANCE/BANKING: confidence + clarity - balance hierarchy, transaction lists w/ categories, transfer flows with confirm states, security ceremonies (2FA), charts that explain. Density: medium, calm by law (money anxiety).
- MOBILITY: time-to-departure - map-first, live positions, ticket purchase, offline tickets. Density: map+card hybrid.

### E. WORK
- PRODUCTIVITY (docs/tasks/notes): flow state - minimal chrome, quick capture, command palette, collaboration cursors, version history. Density: medium.
- ADMINISTRATION/PORTAL: safe control - grouped settings, validation, audit logs, roles/permissions, danger zones, impersonation. Density: high, calm. (This is what "administrative app/portal" means - webapp class.)
- ANALYTICS/BI: explain the business - KPI row, time-range first, chart grammar (trend/compare/composition), drill-down, export, annotations. Density: high, data-ink.
- MANAGEMENT/OPS (queues/cases/orders): throughput - filter bar, prioritized lists, detail drawer, bulk actions, assignment, SLA indicators, activity feed. Density: high.
- CRM: relationship context - timeline per contact, pipeline boards, next-best-action. Density: medium-high.
- DEVELOPER TOOLS: precision + speed - code with syntax themes, terminal, diff views, API explorers, keyboard-only flows. Density: high, dark preference.
- INTERNAL COMMS/INTRANET: reach + read states - announcement hierarchy, org directory, policy search. Density: medium.

### F. BODY & LIFE
- FITNESS/HEALTH tracking: habit loops - streaks WITHOUT shame design, activity rings/progress, workout player (timer-first), trends that forgive, health-data privacy states. Density: glanceable. Motion: encouraging, never punitive.
- WELLNESS/MEDITATION: calm IS the product - sessions, breathing pacing, progress as reflection not gamification. Density: low.
- LEARNING/COURSES: completion architecture - curriculum spine, lesson player, progress persistence, quiz states, certificates. Density: medium.
- TRAVEL PLANNING: dream-to-itinerary - inspiration boards, day plans, booking fragments, maps. Density: visual.
- SMART HOME/IOT: state at a glance - device tiles, room grouping, scenes, automations editor. Density: tile-based.

### G. MARKETING FAMILY (web, brand-serving)
- BRAND storytelling site: narrative world-building - scroll chapters, full-bleed imagery, editorial asymmetry. Extremity 100%.
- LANDING page: one conversion - promise/proof/objection/CTA rhythm, sticky CTA, A/B-clean. Extremity 80%.
- PRODUCT marketing: feature narrative - screenshots, diagrams, comparisons, pricing tiers. Extremity 70%.
- CAMPAIGN microsite: one campaign moment - heavy motion, deadline mechanics. Extremity 100%, short-lived.

## Cross-cutting best practices (apply everywhere)
- Empty, loading, error, offline, permission states are DESIGNED, never default.
- Focus rings, keyboard paths, reduced-motion variants, contrast - accessibility is baseline craft.
- Notification design: triage value (does it earn the interruption?) per archetype - fitness encourages, finance confirms, social summarizes.
- Onboarding: value before account where possible; progressive disclosure of settings.
- Density and motion follow USER MODE: browsing=airy/playful, consuming=immersive/quiet, working=dense/fast, transacting=clear/reassuring.
