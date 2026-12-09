# Atomic Anatomy — the composition law for UI surfaces

Every composed UI surface follows Atomic Design. This rule makes the anatomy law
mechanical, not a style preference.

## The law

1. **A surface that composes two or more stock primitives is a MOLECULE.** It lives
   in the project UI-kit layer (`ui/src/components/<domain>/<name>.tsx`), never
   inline in a page or panel file.
2. **The molecule owns its markup anatomy.** It defines its own slots
   (`data-slot="<molecule>-<part>"`). The vendored stock primitives are consumed
   INSIDE the molecule — their logic is used, their markup anatomy is not exposed.
3. **No CSS-override layers against stock class names or stock data-slots.** If a
   stylesheet neutralizes stock classes (`[data-slot='input-group']`,
   `.bg-input`, …) to make a composition look right, the composition is wrong —
   extract the molecule instead. Each patch layer is a finding.
4. **One box per state.** A focus ring, a border, a radius lives on the molecule's
   shell slot. If a state visibly wraps MORE THAN ONE box (the two-box ring
   failure), the anatomy is broken — that is a lint finding, not a styling tweak.
5. **Kit-cycle registration.** A new molecule is a KIT-R1 candidate: FC entry +
   harvest at project close. Registered molecules are consumed everywhere (one source,
   no scope divergence).

## Enforcement

- Review check (no script checks it): static stock classes on a molecule shell
  and override selectors against stock slots are findings.
- Review check: every state wraps exactly one box.
