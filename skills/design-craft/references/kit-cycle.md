# Component Lookup Order (binding)

## Component lookup order (binding)

Before creating ANY component (Atom/Molecule/Organism), search in this order:

7. **Project UI-Kit first** — the project's own components (project molecules,
   project compositions, `design/` in the project).
8. **Global UI-Kit second** — the D5 stock kit-base + FC-registered organisms
   (`design/ui-kit/`, FC-REGISTRY.json).
9. **New component only if neither fits** — built with OWNER ACCEPTANCE, flows
   into the project UI-Kit; if it is not project-specific and is globally
   usable, back-port it into the global kit (harvest at project close, full state
   matrix + FC-ID).

Project solutions take precedence over generic ones — the kit follows the
project, never the other way around. Enforcement: the kit-cycle rule of `kit_only_lint`
(unregistered new project component = kit-cycle finding).
