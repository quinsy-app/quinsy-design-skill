# Learning from the user

Every correction the user gives is a rule from then on, not a one-off fix.

1. Write each correction into `design/blend/lessons.md` the moment it arrives: the user's words, the rule you
   derive from it (checkable: "no section sequence a template could produce", not "be more creative"), and
   which files it changes.
2. Apply it to everything already built, not only to the next screen.
3. The critic reads `lessons.md` and checks every rule in it on every screen; a broken lesson is a HIGH finding.
4. Before each new screen, re-read `lessons.md`.
5. At handover, list which lessons are project-specific (taste of this brand) and which look general (a
   tell any design would have); the general ones are candidates for this skill's own method files.
6. Give every lesson a check type in `lessons.md`: `script` (a check in `tools/conform.py` or a waiver), `measure` (a number
   in `attributes.json`), `rule` (an id in `rules/FLOOR.md`) or `sight` (only the critic can judge it). Prefer the first
   three: a lesson that can be measured is added to the blend's files at once and every later screen is checked by the tools,
   not by memory. Only what stays `sight` is left to the critic.

## Keep them few and consistent (`tools/lessons.py`)
Write each lesson as a block:

```
## L3 accent means "now" only
status: active
check: measure
rule: the accent marks only the live state; never a heading, a border or a background
words: "the yellow should only say: this is happening now"
```

- At most seven lessons are `active`. A measurable lesson becomes a number in `attributes.json` or an id in
  `rules/FLOOR.md` and is set to `merged`: the tools check it from then on, nobody has to remember it.
- Two active lessons that pull in opposite directions (darker / lighter, denser / airier on the same subject) are
  a conflict. Ask the owner which one wins. Mark the winner `overrides: L<n>` and retire the other one.
- `python3 tools/lessons.py check` finds both problems. `phase.py` will not start a screen or pass the board while it
  reports any. Builders and critics read `python3 tools/lessons.py active`, not the whole file.
