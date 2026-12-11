# Card: codify (numbers from the references)
1. `python3 tools/codify.py init --measure design/refs/measure.json --skeleton N --intruder M`
2. Fill what it lists as null in `design/blend/attributes.json` and `target-vector.json`: persona axes, palette roles,
   accent ceiling and rule, void floors, type families (real face names), states.
3. `python3 tools/codify.py motion` then `python3 tools/codify.py validate` until it reports nothing.
Every number keeps its source reference.
