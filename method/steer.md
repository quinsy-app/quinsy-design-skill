# Steering with verbs

The owner steers with a word; the words move numbers that stay inspectable. `python3 tools/steer.py <verb> --surface <kind>`
edits `design/blend/target-vector.json` (under `surface_overrides`), recompiles the motion budget when tempo moves, appends
to `design/blend/steer-log.md`, and marks the surface's screens for rebuild in `design/state.json`. `phase.py status` then
says which screen to rebuild; a rebuilt screen goes through render, conform and critic again.

| verb | moves | use when |
|---|---|---|
| `bolder` | expression +15, assertion +10, dial +15 | the screen is safe and could belong to anyone |
| `quieter` | expression -15, assertion -10, tempo -10, dial -15 | the screen shouts over the product's job |
| `distill` | depth -15, structure +5, void floor +0.05, dial -5 | there is more on the page than the story needs |
| `polish` | no number moves | final pass: floor, states, critic round |
| `harden` | no number moves | audit states, errors, overlong content, 390 px |

Rules: a verb changes the dials, never the brand assets, the world facts or the copy's claims. Two verbs in the same
direction on the same surface mean the blend was wrong: go back to the board and ask the owner. Every steer is a line in
`steer-log.md`; the critic reads it with `lessons.md`.
