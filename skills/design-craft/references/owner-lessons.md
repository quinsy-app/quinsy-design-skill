# User lessons: a design correction becomes a checkable rule

Standalone edition (quinsy-design): the lessons live in one file, `design/blend/lessons.md`, as
`method/learning.md` describes. A user correction on the board ("an accent colour is missing") becomes rules
the critic checks on every screen; in the probe runs the critic found and closed a breach the builder had
missed.

## When

The user corrects a design (board, design-system page, screen) in words. Not for the builder's or the
critic's own findings: those stay in the critique.

## How

1. Write the lesson into `design/blend/lessons.md` the moment it arrives, one heading per lesson: the user's
   words verbatim, what they mean for this design, the rules (each one checkable on a render or in the
   source, numbered L<n>.<m>), and the files the lesson changes.
2. Apply the lesson to the board or page first, show it again, then go on.
3. A later correction that contradicts a lesson supersedes it: mark the old lesson "superseded by L<n>" and
   keep it; never delete a lesson.

## Check

- Every user design correction has at least one rule in `design/blend/lessons.md`.
- The design critic checks every rule that is not superseded on every screen; a breach is a HIGH finding.
