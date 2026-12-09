# Design Knowledge — Digital Brand Development & Strategy

> **Method, not a default.** The examples, names, rates and screens in this file belong to other products. Take the shape. Take nouns, numbers and screens from `design/world.md` and the user's own decisions. Never import a rate or threshold from this file as a fact about this product; write `not measured` instead.
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (design/blend/) (`design/tokens.css` and `design/blend/definition.md` with its persona). The example numbers in this file are illustrations — never import them as facts about the product.

## 1. Core Concept

Brand development bridges **product strategy** (what the product does, for whom, and why it wins) with **user perception** (how people experience it across every touchpoint). In Quinsy Forge, a brand is never a colour picked in isolation — it is a single, traceable chain:

- **Brand Strategy (Foundation):** Positioning, target audience, value proposition, competitor contrast, and 3–5 word personality.
- **Verbal Identity (Voice):** Naming structure, thesis with competitor substitution test, messaging pillars, and context-specific microcopy.
- **Visual Identity (System):** Responsive sign/logo (`signature/`), contrast-checked colour roles (`tokens.css`), Google/OS typography pairing (`design/typography`), imagery, iconography, and motion budget (`persona.json`).
- **Product & UX Integration:** How brand rules flow into `design/blend/definition.md`, the component catalog (`1c-design-system`), screens (`1c-ui`), and `design/package.json`.

## 2. Phase 1: Brand Strategy & Positioning

Before any colour, typeface, or mark is proposed:

- **Target Audience & Pain:** Name the primary user, their digital maturity, and the concrete bottleneck from `kickoff` and `creative`.
- **Competitive Whitespace:** Name the three nearest competitors, list the category's visual and verbal clichés, and explicitly strike them.
- **Brand Core:**
  - *Purpose (Why):* Why the product exists beyond features.
  - *Value Proposition (What & How):* Concrete functional and emotional outcome.
  - *Positioning & Substitution Test:* One sentence true of this product that turns false when the nearest competitor's name is substituted.
- **Brand Personality:** 3–5 core adjectives plus the eight persona axes (`tempo`, `expression`, `formality`, `warmth`, `structure`, `assertion`, `modality`, `depth`) and 3–5 first-person sentences (`persona_prose`).

## 3. Phase 2: Verbal Identity

How the brand speaks across marketing pages, onboarding, empty states, and errors:

- **Naming Structure:** State whether the brand uses one monolithic name (with plain module descriptors), endorsed names, or separate names (`brand-architecture`).
- **Messaging Pillars:** One core thesis plus up to three supporting claims, each backed by a mechanism or evidence.
- **Tone of Voice Matrix:** Keep personality constant while adapting tone by context (marketing hero, product UI/onboarding, success, empty state, error, refusal). Errors name what happened and the recovery step without blaming the user. Zero emojis anywhere; no empty filler words.

## 4. Phase 3: Visual Identity System

- **Responsive Sign System:** Primary mark/wordmark lockup plus 1:1 signet/favicon (`sign.svg`, `sign-mono.svg`, `sign-reversed.svg`, `favicon.svg` — see `16-logo-and-signet.md`).
- **Colour System (Continuous Ramp + 4 Canon Tones + Same-Canon Semantics):** Never leave a palette as "two light chips and the rest dark." Present a continuous tonal gradient/ramp from deepest ground to lightest highlight with the **chosen core brand colours** clearly highlighted along the ramp, add **4 supporting tones in the same colour canon** for hierarchy/surfaces/illustrations, and derive **Alert/Warning, Info, Error, and Success** within the **same temperature and saturation family** (minimum 4.5:1 text contrast, 3.0:1 large/UI). Primary accent covers <= 5% of UI surfaces.
- **Typography System:** Paired via `design/typography` (Display + Body + optional Mono from Google Fonts or OS stacks — never limited to bundled fonts). Matched x-height, tabular figures (`tnum`) for metrics, verified diacritics.
- **Imagery, Iconography & Motion:** Explicit imagery do/don't rules (no stock AI clichés), SVG-only iconography with consistent stroke weight, and motion durations/distances derived from the persona's `tempo` and `expression`.

## 5. Bridging Strategy to Design Decisions

| Strategic Indicator | Verbal Translation | Visual & UI Translation |
|---|---|---|
| B2B / Operational / Evidence-led | Formal, objective, verifiable | Structured grid, restrained neutrals, neo-grotesque or humanist sans, sharp radii (`4–6 px`) |
| Consumer / Expressive / Lifestyle | Conversational, warm, energetic | Higher contrast, expressive display type, softer radii (`12–16 px`), livelier motion |
| Editorial / Trust / Heritage | Thoughtful, measured, refined | Generous whitespace, warm neutrals, transitional/high-contrast serif display, calm motion |
| Developer Tool / Local Studio | Direct, technical, no-fluff | Light + dark mode, monospace accents for data/hashes, compact density, crisp geometric type |

## 6. HITL Direction & Brand Book Deliverables

- **Three Genuine Directions First:** Present three distinct brand directions to the owner before locking one; the two unchosen directions become the documented `data-rejected` entries with the owner's own words.
- **Full-Stage Product & Marketing Showcase (No Thumbnail Cards):** A real Brand Book shows applications at generous, inspectable scale (never cramped mini-cards) across both **product UI** (App Shell, Hard-Stop Gate, Signed Report) and **marketing communication** (Full-width Hero Stage, LinkedIn Post 1200x627, Instagram Post 1:1).
- **Anti-Slop Gate on Brand Artifacts:** Run `slop_scan.py` and audit against `../rules/01-slop-tell-catalog.md` before presenting `forge/docs/brand/index.html (Quinsy Forge only, not part of this skill)` — eliminate nested card-in-card chrome, decorative `border-left` accent strips, pill-badge clusters, decorative status dots, and banned hype phrases.
- **Deliverables:** `design/brand-spec.json`, `design/persona.json`, `design/brand-rules.json` (11 sections), `forge/docs/brand/signature/ (Quinsy Forge only, not part of this skill)`, `forge/docs/brand/index.html (Quinsy Forge only, not part of this skill)` (brand board with visible sign, palette roles, type specimens, voice samples, imagery rule, motion budget, and provenance), `design/blend/definition.md`, and `design/package.json`.
