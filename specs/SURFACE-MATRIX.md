# Surface matrix - how one direction becomes six products (v1)
The direction core (palette shares, type voice, material, motion character, ornament kit) is CONSTANT across
surfaces. Each surface has its own LAYOUT LAWS and an EXTREMITY DIAL - how far the direction may push.

| surface | job | layout laws | extremity dial |
|---|---|---|---|
| marketing website | brand expression, storytelling | free architecture from the layout system, narrative sections, full-bleed imagery bands, editorial asymmetry allowed | 100% - the most extreme composition lives here |
| landing page | convert (lead/sale) | single-goal architecture: hero promise -> proof -> CTA rhythm; distraction budget ~0; A/B-friendly blocks | 80% - brand voice full, structure strictly conversion-shaped |
| ecommerce / store | browse + buy | structured, scannable: category nav, product grids (airy OR compact per brand identity - density is a brand decision), trust surfaces (shipping/returns), PDP hierarchy | 60% - core in brand chrome, product surfaces stay legible |
| webapp | work (dashboards, lists, data viz, KPIs, notifications, account) | functional density: sidebar/topbar chrome, data tables, charts, notification center, account menu; direction lives in chrome + data-viz styling, NOT in layout experiments | 40% - the app must work; brand shows in materials, colors, type, motion |
| mobile (per use case) | touch usability first | single column, thumb-reach CTAs, bottom navigation for apps, collapsible narrative for marketing; aims at the SAME use case (marketing/landing/ecommerce/webapp) | follows the target surface, minus width-dependent extremity |
| read (docs, articles, guides) | the visitor understands something | structure for comprehension first: one reading path, measure 65-75ch, wayfinding, update stamps, sources | 20% - restraint and precision are the ambition |
| experience (portfolio, gallery, showcase) | the visitor is inside the work | the artifact leads and chrome recedes; the work itself fills the first viewport | 100% - the work, not the chrome |
| desktop (per use case) | pointer precision + density | multi-pane windows, keyboard affordances, denser data tables | follows the target surface, plus pane density |

Rules:
1. The core is enforced by tokens.css + attributes.json (checked by tools/conform.py) everywhere; only layout/architecture varies per surface.
2. Extremity dial values are the pack's calibration - the fidelity gate checks the CORE (palette, accent share,
   type voice) on every surface, while allowing layout freedom per surface.
3. Mobile/desktop are NOT copies: they re-aim at the same use case with different ergonomics.
4. Ecommerce density variant (airy vs compact) is a pack-level flag set by brand identity.
5. Every pack ships demo screens for ALL surfaces it claims (see DESIGN-PACK-SPEC screens/).

Companion: PRODUCT-TAXONOMY.md (the archetype layer - what the user DOES) and USE-CASE-ARCHETYPES.md (work-context component inventories).

Surface kinds for `phase.py screen add --surface`: persuade (marketing, landing, pricing), operate (apps, dashboards, tools), read, experience. `attributes.json` keeps void floors and `target-vector.json` keeps numeric overrides per kind.
