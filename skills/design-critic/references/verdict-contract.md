# Verdict contract — the review shape and its gates

Load this before writing any critic verdict. The report shape, evidence
rule, and block verdict are in this SKILL.md; this contract names WHERE
each mechanical check lives, so a verdict never claims more than its gates
cover.

## The gate-to-defect-class table

| Defect class | The gate that covers it | Run on |
|---|---|---|
| source slop (tells in copy/code) | slop_scan (`../../../anti-slop`, tell-greps) | source files |
| render-state slop (text merges, badge glue) | `../../../tools/render.py` at 390 and 1440, then look at every PNG | rendered page |
| hex/tokens/kit-cycle | `forge/skills/forge/gate-check/scripts/kit_only_lint.py (Quinsy Forge only, not part of this skill) <repo>` | source |
| layout tells | `07-layout-tells.md` (visual-check `layout_tells.py`) | rendered |
| chart honesty | dataviz_lint.py (pro design pack) | chart markup |
| nav structure | ia_audit.py (pro design pack) | nav markup |

## The report shape (binding)

1. One consolidated findings table; one root cause per row; every row
   cites the element and the rule file + section it violates.
2. Evidence rule: a finding without the exact element and the exact defect
   is dropped, not softened.
3. "Considered but rejected" section (what was checked and passed).
4. Verdict line: Approve / Needs changes / Block. A HIGH finding blocks.

## The scope honesty law

Never accept a gate PASS as proof for a defect class that gate does not
cover (slop_scan is blind to render-state defects; a source-clean file can
be render-broken). The verdict names which gates ran. A verdict on a
rendered surface without render_slop_check on BOTH viewports is invalid.
