# Brand persona - the character layer (v1)
A blend gets a PERSONA: a prose portrait plus eight trait values. The persona answers "WHO is
speaking through this interface" - and it DETERMINES the design parameters that static attributes (palette,
type) do not: pacing, copy tone, interaction temperament, ornament tolerance.

## The eight trait axes (0-100, with named poles)
1. TEMPO (gemuetlich 0 <-> schnell 100): motion durations, transition speed, reveal rhythm, how fast CTAs push
2. EXPRESSION (zurueckhaltend 0 <-> ausdrucksstark 100): extremity dial offset, ornament density, motion drama
3. FORMALITY (locker 0 <-> foermlich 100): copy tone, address form, capitalization playfulness, button label style
4. WARMTH (distanziert 0 <-> partnerlich 100): micro-copy warmth, empty states, error tone, personal pronouns
5. STRUCTURE (spontan 0 <-> systematisch 100): grid strictness, alignment tolerance, layout experiment budget
6. ASSERTION (bescheiden 0 <-> vorlaut 100): size of claims, superlatives allowed?, CTA insistence, self-reference
7. MODALITY (woerter 0 <-> bilder/video 100): how the persona prefers to communicate - imagery/video density
   vs text density, illustration-led vs typography-led heroes, icons vs labels, motion as storyteller vs as
   feedback only. high: full-bleed imagery, video heroes, icon-first UI, minimal captions. low: editorial
   typography-led, text explains, images illustrate specific claims only
8. DEPTH (oberflaechlich 0 <-> detailliert 100): how much explanation the persona owes the visitor - spec
   completeness, micro-copy completeness, feature explanation depth, documentation links, footnotes vs slogans.
   high: full specs, every claim substantiated, technical tables, complete liner notes. low: one-line claims,
   atmosphere over explanation, details on demand (hidden behind "mehr erfahren")

## Trait -> design mapping (the contract)
- TEMPO low: entrances 900-1600ms, one reveal per viewport, no auto-carousels. high: 150-400ms, staggered, eager
- EXPRESSION low: flat surfaces, hairlines, no glow; high: gradients, glows, oversized display, skew/tilt allowed
- FORMALITY high: Sie/You, full sentences, no contractions; low: du/first names, fragments, contractions
- WARMTH low: neutral empty states ("Keine Eintraege"); high: humane empty states ("Hier ist es noch ruhig - dein
  erster Eintrag gehoert dir"), apologies where things break
- STRUCTURE high: strict grids, aligned everything, experimental layouts only inside defined frames; low: broken
  grids, tilt, overlapping allowed
- ASSERTION low: claims understated, no superlatives, CTAs like "Ansehen"; high: "Das beste Werkzeug", prominent
  CTAs, product shown everywhere
- MODALITY high: hero = image/video with text overlay only; product cards image-first; icons above labels;
  photography budget high. low: hero = typographic statement; image only where it proves a claim; text-first cards
- DEPTH high: PDPs with full spec tables, features with 2-3 sentence explanations, complete micro-copy, glossary
  links. low: one-line features, details behind expandables, atmosphere copy carries the page

## Persona prose (required alongside the numbers)
3-5 sentences, first person where useful: "Ich bin selbstbewusst, aber nie laut. Ich habe Zeit..." - the
designer and critic read the prose to judge consistency; the numbers make it checkable.

## Composition in blends
A blend's persona = trait-wise average, weighted by skeleton dominance (skeleton ~60/40), THEN a new prose
portrait written for the mix. Never inherited verbatim (same rule as emotion targets).

## Consistency gate
Critic check: every screen must be consistent with its persona (a "leise, introvertiert" screen with 0.3s
spring animations and neon glow fails). The persona numbers compile into the motion budget, copy tone guide and
extremity dial - so consistency is checkable, not a taste verdict.
