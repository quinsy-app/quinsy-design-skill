# Board read: one reference image

Do it for every reference, with vision, before the blend. Output `design/refs/<n>-read.md`, starting with two lines:
`role: feel` or `role: anti` (an image of how it must NOT look), and `category: own` (a page or app of the product's
own category) or `category: other` (anything else: print, objects, rooms, film, another trade). `phase.py` needs two
feel references from outside the category (method/composition.md).

1. **Full read**: what is it, what is its overall register in ONE word (merchant, graffiti, liturgical,
   clinical, pop, archive...).
2. **Zoom passes**: `python3 tools/crop_tall.py design/refs/crops <image> --quadrants` cuts a full-page
   screenshot into screen-high slices and every image or slice into quarters; read each piece. Small motifs
   hide in corners; a headline-level read misses them, and a tall screenshot seen whole is too small to read.
3. **Element inventory**: every visual element with its material class:
   GRAPHIC (flat, vectorisable: CSS/SVG can build it) | PHOTOREALISTIC (fibre, light, depth: needs an image) |
   TYPE treatment (lettering, letterform as object, label grammar).
   Include: lettering, motifs, patterns, materials, composition devices, colour system, control-like shapes
   (tags, stamps, chips, tickets, buttons), edges and borders, shadows, texture.
4. **Measured block** from `tools/measure_refs.py`: palette with shares, accent candidates, void share,
   symmetry, saturation, key (borders are trimmed, tall screenshots measured in slices). Correct the palette by
   eye if the image misleads the measure, and say so.
5. **Collage density**: single-layer poster or multi-layer collage? If collage, the page must transfer the
   stacking.
6. **Connective tissue**: what holds the elements together (label bands, shared shadows, rules, tape)?
   Decoration must later appear BETWEEN sections too, not only inside them.
7. **Motion** (video references): what moves, how fast, what triggers it (scroll, hover, time), what it
   explains. Motion is vocabulary like a motif.
8. **Persona read**: a first guess on the eight axes (method/persona.md) with one reason each.
9. **Transfer table**: element -> UI role (visual anchor | UI component | background layer | motion mechanic)
   -> where it will land. NOT 1:1: garlands may become a scrolling floral line, a stamp may become the
   status chip, a ticket may become the price card.

The read is wrong sometimes: if a later look shows an element is flat where you called it photorealistic,
fix the read before the blend.
