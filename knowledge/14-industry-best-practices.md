# Industry best practices — the designer's external anchors (2026, verified live)
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (`design/blend/definition.md`) and `design/tokens.css`. The example numbers in this file are illustrations — never import them as facts about the product.


All URLs in this file were fetched and read on 2026-11-27 by a research
pass. The verify-before-citing duty still applies for any future date.
The engine's own standards (kernels, class baselines, the motion tokens)
stay the excellence bar — these are the industry anchors AROUND them.

## Nielsen Norman Group — the 10 usability heuristics

https://www.nngroup.com/articles/ten-usability-heuristics/

- The heuristics are RULES OF THUMB for heuristic evaluation, not a
  checklist — the evaluation runs them as a lens, findings are prioritized
  by severity with multiple independent reviewers.
- Verified on-page: visibility of system status (immediate feedback, no
  consequential action without it); match with the real world (user
  language, natural mapping).
- No 2026 revision exists as of the fetch date — the list stands.

## Figma — variables, modes, Dev Mode

https://help.figma.com/hc/en-us/articles/15339657135383-Guide-to-variables-in-Figma

- Variables are the design-token layer in Figma (color, spacing, text,
  boolean); Modes drive theming (light/dark), device sizes, language
  variants — the bridge to the token sheet discipline (one token source,
  no duplicate ramps).
- Team-library publishing (Professional tier and up) and API access make
  token-sync with code mechanical.
- Dev Mode (Shift+D): Ready-for-dev frames with annotations, variant
  inspection without editing, ticket/doc/code linking (Jira, GitHub,
  Storybook). Overview:
  https://help.figma.com/hc/en-us/articles/15023124644247-Guide-to-Dev-Mode-in-Figma

## Apple HIG — Liquid Glass and materials

https://developer.apple.com/design/human-interface-guidelines/materials

- Liquid Glass is a FUNCTIONAL layer for controls and navigation (tab
  bars, sidebars) that floats over content — never a content-layer
  material (exception: transient interactive controls like sliders,
  toggles).
- Use sparingly; system-framework components pick it up automatically.
- Context: WWDC25 "Meet Liquid Glass" —
  https://developer.apple.com/videos/play/wwdc2025/219/

## Material 3 Expressive

https://m3.material.io/blog/building-with-m3-expressive

- Hero moments: expressive means bundle only at emotionally central
  interactions (the dominant primary button) — matches the engine's
  delight-dosage law (one moment, at a declared slot).
- New components, motion physics, color updates; Figma design kit +
  Jetpack Compose alpha available. Google's "4x faster key-UI-finding"
  claim is Google's own study, NOT independently verified.

## Microsoft Inclusive Design

https://inclusive.microsoft.design/

- Recognize exclusion (exclusion is a person/experience mismatch), learn
  from diversity (involve perspectives early and continuously), solve for
  one and extend to many. The toolkit carries the activities and
  manuals.

## The engine boundary (binding)

Where industry practice and the engine's design-pack pipeline collide,
the engine wins for ENGINE work: the kernels, class baselines and locked
tokens are the compiled excellence. The anchors above govern the
CRAFT-LEVEL decisions the engine does not lock — and every use cites the
verified URL, never a memory.
