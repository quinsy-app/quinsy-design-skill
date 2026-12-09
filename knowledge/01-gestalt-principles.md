# Design Knowledge — Gestalt Principles in UI

> **Method, not a default.** The examples, names, rates and screens in this file belong to other products. Take the shape. Take nouns, numbers and screens from `design/world.md` and the user's own decisions. Never import a rate or threshold from this file as a fact about this product; write `not measured` instead.
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (`design/blend/definition.md`) and `design/tokens.css`. The example numbers in this file are illustrations — never import them as facts about the product.

Gestalt principles describe how the human eye groups visual elements before the brain
consciously interprets them. Applied to digital interfaces, they determine whether a
layout reads as organized or chaotic before a single word is processed.

## Proximity

Elements that are close together are perceived as a group. This is the most powerful
grouping signal in UI.

**Applied:** in a form, fields that belong to one section are closer to each other
than to the next section. The gap between sections is larger than the gap between
label and input. The spacing hierarchy communicates structure without borders.

**Failure mode:** equal spacing everywhere. When a form has 8px gaps between all
elements — between label and input, between fields, between sections — the structure
is invisible. The user has to read every label to understand the grouping.

**Rule:** the gap between groups must be visually larger than the gap within groups.
A ratio of at least 2:1 is the minimum. 3:1 is clearer.

## Similarity

Elements that look similar are perceived as related. Shape, color, and size are the
primary similarity signals.

**Applied:** all primary action buttons share the same visual treatment (color, radius,
weight). All secondary actions share a different treatment. The user learns the system
from the first screen and applies it everywhere.

**Failure mode:** buttons in different parts of the same product look different for no
reason. One screen uses a filled button; another uses an outlined button for the same
function. The user cannot transfer their learning.

**Rule:** the same visual treatment signals the same function. Different visual treatment
signals a different function. This is not decoration — it is the information layer.

## Continuation

The eye follows lines and curves to their implied endpoint. Visual alignment creates
implied lines that guide attention.

**Applied:** a column of text that starts at the same x-position creates a strong left
edge. The eye follows it down. A list of items that are misaligned has no edge — the
eye has to work to find the structure.

**Rule:** align elements on a shared axis. Use a grid. Left-align most text. The
alignment is not aesthetic preference — it is a navigation system for the eye.

## Closure

The mind fills in gaps to complete a recognizable shape. Incomplete borders still read
as containers.

**Applied in modals:** a modal with a visible top border and an implied bottom (content
fades to background) reads as a contained surface even without a full border.

**Applied in progress:** a progress bar at 70% is perceived as 100% − 30%, not as a
shape that is 70% of some total. The closure makes the missing part visible.

## Figure and ground

The eye distinguishes a foreground figure from a background. Everything that is not the
figure recedes. Only one layer can be figure at a time.

**Applied in modals:** the modal is the figure. The dimmed background is the ground.
If the background is not dimmed enough (less than 40% opacity overlay), the figure
and ground compete and the modal feels unstable.

**Applied in navigation:** the active item in navigation is the figure. All other items
are ground. If all items are the same visual weight, there is no figure. The user does
not know where they are.

**Failure mode:** multiple high-contrast elements on the same screen. Each one demands
to be the figure. The user cannot determine what to look at first.

## Common fate

Elements that move together are perceived as a group. This applies to animation.

**Applied:** when a sidebar slides in, the content it contains moves with it. This
communicates that they are one unit. If the sidebar slides in and the content fades in
separately, the relationship is broken.

**Rule in animation:** elements that belong together animate together (same duration,
same direction). Elements that are independent animate independently.

## Standards delta 2026 (supplements — full context in 13-standards-delta.md)

The base content above stands. These additions name what changed since it
was written; sources and the verify-before-verdict duty live in
13-standards-delta.md.

- View Transitions give common-fate continuity natively (same-document Baseline)
- container queries scale grouping spacing at the container, not the viewport
- WCAG 2.2 1.4.11 applies to group boundaries/separators (contrast)
