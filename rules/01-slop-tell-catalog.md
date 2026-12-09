# Slop Tell Catalog — Named AI-Made Tells for anti-slop/design
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (`design/blend/definition.md`) and `design/tokens.css`. The example numbers in this file are illustrations — never import them as facts about the product.


Every tell is named and specific. "Generic" is not a tell. These are. One tell is a test, not a pixel pattern:
**Interchangeability.** Cover the product name and the sign. If a paragraph, a headline or a button label still reads true of a
competitor, it is this tell. The fix is never a synonym: replace it with a noun from the project's language page, a state, a number
with a source (or `not measured`) and one refusal. Applies to prose pages and to rendered marketing sections. The reviewer is
`anti-slop/substitution-critic`; its tests T1 to T6 are the procedure.

## Category 1 — Color tells (the most visible)

**Purple-to-blue gradient on the hero.** The single most common AI tell. No real brand chose
this for this product. It is the model's default "looks designed." Fix: a single, chosen,
intentional accent color. A gradient the design system does not declare is this tell. One it declares
(`--gradient-<name>` in tokens.css) is the brand's finish: it stays, and stripping it is the defect.

**Default indigo accent (#6366f1 or close).** The shadcn/ui default. If nobody chose this,
nobody can explain why. Fix: derive the accent from the brand DNA R-round answer.

**Six accent colors.** Marketing page with six different colored highlights. Signals "I added
color to show variety." Fix: one signature color, one semantic status color (error/success),
nothing else without a named role.

**Cream + thin serif + italic accent + pill buttons.** The "tasteful AI" cluster. All elements
feel deliberate; together they form the uniform that every "refined" AI landing page wears. Fix:
ensure at least one element is specifically this product's, not a default configuration.

**Warm terracotta + off-white.** The wellness/lifestyle default. Any product that is not wellness,
lifestyle, or food is wearing someone else's clothes. Fix: derive palette from the product's domain.

**Dark mode + neon accent.** The "developer tool" default. Used for fintech, productivity tools,
AI products, and anything "modern." If the brand DNA didn't specify this energy, it's a uniform.

**Rainbow list.** A feature list where each bullet has a different icon color. No hierarchy,
decoration pretending to be information. Fix: monochrome icons or a single accent for the
one thing that matters most.

## Category 2 — Layout and composition tells

**Icon-in-a-pale-chip above every feature card.** The single most recognizable AI-made composition.
A grid of cards, each with a rounded-square tile carrying a Lucide icon in a soft background.
Nothing distinguishes one from another. Nothing communicates priority. Fix: if features have
unequal importance (they always do), the layout must show it. The recommended card is visually
different from the others. Hierarchy is design; uniformity is not.

**Same-weight cards that hide the current priority.** Three or four cards, equal size, equal
padding, equal contrast. The model composed them to look "balanced." Fix: the most important
thing is bigger, louder, or placed first. Balance is for backgrounds; the content has a priority.

**A section of features that lists more than the visitor can remember.** Eight feature bullets
under "Why choose us" means the visitor remembers none. Fix: three or fewer. What is the one
thing this product does that no other does?

**Nested cards.** A card inside a card inside a card. Each nesting adds padding and radius.
The result is small content inside three layers of chrome. Fix: flatten the hierarchy. Cards are
for prominence; a row is for inventory.

**Rounded-square icon tile above every heading.** Each section introduced by a floating tile
carrying an icon. The tile adds no information. It says "I tried to add visual interest here."
Fix: either the section needs a visual and that visual is content (a screenshot, a diagram), or
the section does not need a visual.

**Hero that misses its screen.** At 1280px, the hero takes the viewport. At 390px, the headline
is 14px and the CTA is half-off-screen. The model built for one width. Fix: test at 390px before
presenting. If it doesn't work there, the hero doesn't work.

**An email sign-up at the end of every page.** The "you should capture leads" reflex. If the
product strategy doesn't include email marketing, this is structural slop. Fix: the CTA at the
bottom of the page matches the product's conversion model, not a generic lead capture.

## Category 3 — Typography tells

**Inter for everything.** The default web font. No brand decision. No personality. If Inter was
not in the brand DNA, it was not chosen; it was defaulted. Fix: either Inter was explicitly chosen
(and why is documented) or a different face that fits the brand DNA is used.

**Type sizes outside the locked scale.** `text-xl` for the hero, `text-base` for the body, and
`text-sm` for captions — but then `text-2xl` for a card title because "it needed to be bigger."
The scale exists so the size encodes the hierarchy. Breaking it once breaks the whole reading.

**Body text unreadable at its real viewport.** A `text-sm` body column at `max-w-prose` on a
1440px monitor. The font renders at 14px over 65ch, which is below the minimum for sustained
reading. Fix: measure the actual rendered size at the actual width before finishing.

**All-caps for labels with wide letter-spacing.** A common "refined" pattern. When overused
(navigation, card titles, section heads, button text, all in caps) it reads as SHOUTING, not
sophistication. Fix: one surface uses it; the others use sentence case.

## Category 4 — Motion tells

**Everything fades in at once.** The page loads and every section fades in simultaneously.
No choreography. No arrival sequence. Just everything appearing at the same time slightly delayed.
Fix: if animation is used at all, it has a lead element and a follow-through. The first thing
the visitor reads arrives first.

**A fireworks show on first load.** Every element has a custom entrance. The page is performing
at the visitor. Fix: motion on first load is for one element, the primary CTA or the primary
message. Everything else arrives quietly or instantly.

**Hover animation that makes the target harder to click.** A card that scales up 1.05 on hover
moves the target from where the pointer was. For link-heavy UIs (navigation, link lists), this
adds friction. Fix: scale on hover only when the element is isolated, not when it is in a dense
list.

**Loading state that obscures the last known content.** A full-page skeleton that replaces
visible content on re-fetch. The visitor knew what was there. Fix: show the last state while
the new one loads, dimmed. Skeleton is for first load.

## Category 5 — States and content tells

**Missing empty state.** The page renders correctly with data. With no data, the content area is
blank. Fix: every surface that renders a list, table, or collection has an empty state. The empty
state names what belongs here and how to add it.

**Missing loading state.** The CTA submits the form; the button does nothing for two seconds.
Fix: every interactive control has a loading state. The control is disabled and shows a spinner
or progress indicator while the action is in flight.

**Lorem ipsum or "Feature 1."** Placeholder content in a surface presented for review. Fix:
domain-realistic data. If the backend doesn't exist, the mock data layer uses real entity names
and realistic values, clearly marked as mock.

**Invented statistics.** "Join 10,000+ satisfied users." No measurement, no source. Fix: if a
number is used, it is real, cited, or the surface does not carry it.

**A form that says thanks without sending anything.** The form submits and shows a success message,
but no network request fires. Fix: the prototype wires to a real endpoint or uses an explicit mock
layer that logs the request, clearly labeled as mock.

## How to apply this catalog in anti-slop/design

Before presenting any designed surface to the owner, run through this catalog. For each tell,
check: is this present? If yes, name it in the findings: "icon-in-a-chip found on the feature
grid." Then fix it. The score runs only after the catalog check is clean.

A surface that carries a named tell is not presented. It is revised. The owner's attention is
not spent on work the agent should have caught itself.

- Colored left-border cards: `border-left: 3-4px solid <semantic color>` on alerts/calls
  (the default AI status treatment). Status carries via dot+label, background tint, or a
  full 1px border with tinted ground - never via a left accent stripe. [owner, 2026-11-24]
