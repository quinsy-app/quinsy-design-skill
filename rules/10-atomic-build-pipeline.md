# Atomic Build Pipeline — atoms, molecules, organisms with full states

Companion to `09-atomic-anatomy.md` (the composition law). While 09 governs HOW
a surface is built, this rule governs the BUILD ORDER and the STATE COVERAGE:
design work flows UP the atomic ladder and THROUGH the kit cycle.

## The build order (design-system step 1c-design-system onward)

1. **Atoms with all states.** Every atom (button, input, badge, icon, token
   surface) is defined with its FULL state matrix: default / hover / active /
   focus-visible / disabled / loading. An atom without its state matrix is not
   done — that is a finding, not a style note.
2. **Molecules composed FROM atoms, with all states.** A molecule consumes the
   project's atoms (never raw stock markup) and defines its own state matrix
   (the shell states + the inherited interactive states).
3. **Organisms composed FROM molecules, with all states.** Same law one level
   up: the organism consumes molecules, defines the section-level states
   (empty / loading / error / populated).

## The flow (kit cycle)

4. **Everything lands in the project UI kit.** Atoms, molecules and organisms
   are project UI-kit files with slots, states and the state matrix — not
   inline compositions in pages or panels.
5. **Globally valuable flows back.** At project close, atoms/molecules/organisms that
   are project-independent (the anatomy is useful beyond this product) become
   KIT-R1 harvest candidates: FC entry + global kit manifest bump. The global
   kit never carries project-specific styling — the swap files carry it.

## Enforcement

- `kit_only_lint` (kit-cycle): a project component that the kit registry does
  not know is a finding. A composition using raw stock markup instead of
  project atoms is a review finding; the anatomy law is in 09-atomic-anatomy.md.
- Design-system review: every atom/molecule/organism ships with its state
  matrix rendered — the component sheet is the proof surface.
