# Card: contract (before building a screen)
Write the `<!-- CONTRACT` comment at the top of `design/screens/<name>.html`, every line 3+ words:
JOB, ARCHETYPE (with its full inventory), THESIS (and the category default it refuses), FIRST-VIEWPORT (exact
composition and the memory test), OBJECT (what is shown, which fact), BEATS (5-8), RECIPES (one per section:
`beat -> recipe -> break`, ids from `python3 tools/recipes.py list`), BREAKS, SPLICE, DIAL (0-100), STRUCTURE.
Then build: every `<section data-beat="..." data-recipe="...">`, tokens from tokens.css, real words from world.md.
Read the active lessons first: `python3 tools/lessons.py active`.
