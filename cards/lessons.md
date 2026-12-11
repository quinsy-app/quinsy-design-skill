# Card: lessons
`python3 tools/lessons.py check` lists the problems in design/blend/lessons.md:
- more than 7 active lessons: move the measurable ones into attributes.json or rules/FLOOR.md and set `status: merged`;
- two lessons pulling in opposite directions: ask the owner which wins, mark the winner `overrides: L<n>`, retire the
  other;
- a lesson without `check:` or with a rule that cannot be checked: rewrite it.
Format: method/learning.md.
