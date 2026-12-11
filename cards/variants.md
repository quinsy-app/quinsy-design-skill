# Card: variants (three first viewports, the owner picks)
1. `python3 tools/recipes.py list --beat hook` and look at `python3 tools/recipes.py sheet --out design/recipes/sheet.html` rendered.
2. Build `design/blend/variants/v1.html`, `v2.html`, `v3.html`: first viewport plus the next section, real words
   from product.md. Each starts with `<!-- VARIANT` / `ROLE:` / `IDEA:` / `RECIPES:` / `-->`.
   Roles: assigned (the blend), alternative (another reading of the refs), default (category-default.md, done well).
3. `python3 tools/render.py design/blend/variants/vN.html design/renders` for each, LOOK at every PNG.
4. Show the owner the three 1440 and 390 renders without saying which is the default. Wait.
Detail: method/composition.md section 3.
