# Universal Design Principles — Surface-Specific Quality Requirements
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (`design/blend/definition.md`) and `design/tokens.css`. The example numbers in this file are illustrations — never import them as facts about the product.


These principles apply to every surface this skill designs. They extend the slop tell
catalog (01) and the scored gate (03) with concrete, checkable requirements per surface type.
Every principle maps to a scored-gate tier: Floor (never ships) or Reflex (deduct points).

---

## Part 1 — Universal principles (all surfaces, all tiers)

### 1.1 Visual hierarchy

The eye must have a path. Every surface has one primary element that is visually loudest, one
secondary group, and everything else is quiet. The visitor reads in this order without needing
to decide where to start.

**Checks (Reflex, −10 each):**
- Two or more elements compete for the loudest position (equal size, equal contrast, equal
  placement). The hierarchy is ambiguous.
- The primary CTA is not the visually loudest interactive element on the surface.
- A section heading and body text are the same visual weight (same size, same color).

**Check (Floor):**
- No element is visually differentiated from the page background (all text same contrast,
  all blocks same surface color). The page has no hierarchy at all.

### 1.2 Consistency and design system

A user who learns a pattern in one part of the product applies that learning everywhere. Any
deviation from the established pattern costs them effort and trust.

**Checks (Reflex, −5 each):**
- A component that serves the same function in two views looks different in those views
  (different radius, different padding, different color role).
- A label uses different vocabulary for the same action in two places ("Download" in one
  view, "Get" in another, for the same function).
- A new token value appears in a component that was not added to `design/tokens/tokens.css`.

**Check (Floor):**
- A hardcoded hex color appears in a component source file (enforced by `tools/conform.py` C05).

### 1.3 Simplicity and cognitive load

Every piece of information and every control on the screen requires attention. Attention is
finite. A screen with more than the user needs to complete their task is a screen that makes
the task harder.

**Checks (Reflex, −5 each):**
- A screen presents more than 5–7 navigation choices at the same level (Miller's Law).
- A form asks for information the product cannot demonstrate it needs in this step.
- A section is present on the screen but serves no task the user has at this point.

### 1.4 Feedback on every interaction

When the user acts, the product immediately acknowledges the action. The user never wonders
whether their input registered.

**Checks (Floor — missing states are a Floor finding):**
- A button has no loading state (the user submits a form; the button does nothing visually
  for the duration of the request).
- A form field has no error state.
- A success action has no confirmation.

**Checks (Reflex, −10 each):**
- An error message says "An error occurred" or "Something went wrong" without naming what
  failed and what the user should do next.
- A loading state blocks the entire view when only a section is loading.

### 1.5 Accessibility (WCAG 2.2 AA — Floor findings, all)

These are non-negotiable. Any one of these is a Floor finding that blocks presentation.

- Text contrast below 4.5:1 for normal text or 3:1 for large text (≥18pt regular or ≥14pt bold).
- Interactive element contrast below 3:1 against its background.
- No visible focus indicator on a keyboard-focusable element.
- An image with meaningful content has no alt text (or has `alt=""`).
- A form field has no programmatic label (no `<label>`, no `aria-label`, no `aria-labelledby`).
- A modal dialog does not trap focus.
- Interactive elements do not have keyboard operability (cannot be activated with Enter or Space).
- Color is the only means of conveying information (error state shown in red only, no icon or text).
- Animation does not respect `prefers-reduced-motion`.

---

## Part 2 — Web apps / Operate surfaces

Apply these in addition to Part 1 when the screen list (`phase.py screen add <name> --surface`, kept in `design/state.json`) declares any view as `operate` mode.

### 2.1 Jobs and flows, not single screens

The user completes a task across multiple screens. Any screen that is visually complete but
does not advance the user toward task completion is decorative.

**Check (Reflex, −10):** A designed screen has no entry point from the previous screen and no
exit point to the next screen in the user's task flow. It exists as a standalone.

### 2.2 States beyond the ideal path

Screens are designed for the happy path. The unhappy path is at least as common.

**Checks (Floor — same as 1.4):**
- Empty state: a list, table, or collection has no empty state.
- Error state: a form or data fetch has no error state.
- Loading state: an asynchronous operation has no loading indicator.

**Check (Reflex, −5):** An offline state exists (user loses connectivity) but the app shows
no feedback or the last-known state is replaced by a blank view.

### 2.3 Forms for practice

A form that asks for information the user cannot supply without leaving the form is broken.

**Checks (Reflex, −5 each):**
- A required field has no hint about the expected format (e.g., a date field with no
  format hint when multiple formats are valid in the user's locale).
- A form has no sensible default for a field that has an obvious best answer for most users.
- Validation errors appear only on submit, not inline as the user types.

### 2.4 Performance as a feature

The difference between a web app that feels native and one that feels slow is response time.

**Check (Reflex, −10):** A route transition takes longer than 200ms with no loading indicator.
(Measured at the prototype: if the prototype has no network calls, check that the transition
animation doesn't delay access to the destination content.)

---

## Part 3 — Marketing pages / Persuade surfaces

Apply these when the screen list (`phase.py screen add <name> --surface`, kept in `design/state.json`) declares any view as `persuade` mode.

### 3.1 F-pattern and scannability

Visitors scan marketing pages in an F-pattern. They read the first line, then skim down the
left edge. If the value is not visible in the first scan, they leave.

**Checks (Reflex, −10 each):**
- The page headline does not answer "what is this?" in one line.
- The first viewport requires the user to scroll to find any action to take.
- Body paragraphs exceed 4 lines without a visual break (subheading, list, or image).
- There is no visible CTA above the fold.

### 3.2 Clear value proposition

The visitor must be able to answer three questions within 5 seconds: What is this? What does
it do for me? What do I do next?

**Check (Floor):** The headline is a brand slogan or a category name that does not answer
"what does this do for me?" (e.g., "The future of work" or "Powerful. Fast. Simple.")

**Check (Reflex, −10):** The page has a "how it works" section that describes the agent's
internal process rather than the user's experience. The visitor cares about their outcome,
not the mechanism.

### 3.3 Conversion path

The path from first view to primary action is unobstructed.

**Checks (Reflex, −5 each):**
- More than three external links appear above the first CTA. External links take the visitor
  away; they should not be more visible than the conversion action.
- The CTA button label is a generic verb ("Submit," "Click here," "Learn more") with no object
  that tells the visitor what they are getting ("Download the free guide," "Start your trial").

### 3.4 Responsive quality

A marketing page that works at 1440px but fails at 390px has not been designed; it has been
sized.

**Checks (Floor):**
- Text is unreadable at 390px (clipped, overflowing, or below 14px rendered size).
- The CTA button is not reachable on mobile without horizontal scroll.

**Checks (Reflex, −10 each):**
- An image that communicates content (a product screenshot, a feature illustration) is hidden
  or cropped into illegibility at 390px.
- Columns that work at desktop collapse to a stacked layout that breaks the narrative sequence
  (e.g., a "step 1, step 2, step 3" row that stacks as step 3, step 2, step 1).

---

## Part 4 — Mobile apps (iOS and Android)

Apply these when the declared archetype is `mobile-app` or when any view is in the screen list (`phase.py screen add <name> --surface`, kept in `design/state.json`)
with a device target of phone.

### 4.1 Thumb zone ergonomics

The natural resting position of the thumb on a phone covers the bottom 60% of the screen.
The upper 40% requires a grip shift. Primary controls live in the bottom zone.

**Checks (Reflex, −10 each):**
- The primary CTA is in the top 40% of the screen with no secondary access path at the bottom.
- Navigation between primary destinations is at the top of the screen (tab bar should be at
  the bottom on iOS; bottom navigation on Android).

### 4.2 Platform conventions

iOS and Android users have learned their platform's interaction model. Deviating from it means
the user must learn a new model just for this app.

**Checks (Reflex, −10 each for iOS):**
- A back navigation arrow points right instead of left.
- A modal sheet cannot be dismissed by swiping down.
- System font is replaced with a custom font for body text in contexts where SF Pro is expected.

**Checks (Reflex, −10 each for Android):**
- The Android back gesture is overridden without providing an in-app equivalent.
- FAB (floating action button) is used for a secondary action, not the primary action of
  the current screen.

### 4.3 Touch targets

An element that is too small to tap reliably is an element that creates frustration.

**Checks (Floor):**
- Any tappable element is smaller than 44×44 pt (iOS) or 48×48 dp (Android). This is a Floor
  finding because it makes the app physically inaccessible to users with motor impairment.

**Checks (Reflex, −5 each):**
- Adjacent tappable elements have less than 8pt of spacing between them. Even if each element
  individually meets the minimum, adjacent small targets are error-prone.

---

## Part 5 — Desktop applications

Apply these when the declared archetype is `desktop-app` or `local-only-app`.

### 5.1 Flexibility and space utilization

Desktop users expect to control their workspace. An application that cannot be resized, that
does not use the available screen space, or that does not let the user adjust the layout
feels like a web page dressed as an app.

**Checks (Reflex, −10 each):**
- The application has a fixed maximum width that leaves more than 20% of the viewport empty
  on a standard 1440px monitor, without the user having a way to expand it.
- Columns or panels cannot be resized or hidden by the user.
- No keyboard shortcuts exist for the three most frequent actions.

### 5.2 Mouse and keyboard optimization

Desktop users are power users. They use the keyboard for efficiency and the mouse for
precision. An application that requires the mouse for everything slows them down.

**Checks (Reflex, −5 each):**
- The primary action in a data view (open, edit, delete a row) is not keyboard-accessible.
- Multi-row selection is not supported in a list or table that holds more than 10 items
  (users need to act on sets, not individual items).
- Right-click on a data item produces no context menu.

### 5.3 Native OS language

Desktop users have learned their OS's interaction model: menu bar on macOS, ribbon on Windows,
standard window controls. Replacing these with custom chrome says "this application thinks
it knows better than your OS."

**Checks (Reflex, −10 each for macOS):**
- The application draws custom window title bar chrome that does not match the OS window
  language (custom traffic lights, non-standard window control placement).
- Application-level actions (Preferences, About, Quit) are not in the application menu.

**Checks (Reflex, −10 each for Windows):**
- The application does not follow Windows snapping behavior when the window is resized.
- Menu structure deviates significantly from File/Edit/View/Help without a documented reason.

### 5.4 Performance with large datasets

A desktop application is often chosen precisely because it handles large datasets that web
apps struggle with. Performance failures on large data are not edge cases.

**Checks (Reflex, −15 each):**
- Scrolling through a table with 500+ rows produces visible lag (frame drops below 30fps).
- Loading a view with a large dataset blocks the UI thread (the window becomes unresponsive).
- Sorting a column with 500+ rows takes more than 500ms without a loading indicator.

---

---

## Part 6 — UX quality dimensions (Morville's Honeycomb, applied)

These five dimensions define how the owner and users evaluate quality. They are not additional
checks — they are the **lens** through which every surface is judged. The slop tell catalog
(01) and the surface-specific checks (Parts 1–5) together map to these dimensions. A surface
that passes all checks but fails one dimension is still a failed surface.

### 6.1 Usability

The application can be learned and used efficiently without confusion. First-time users can
complete the primary task. Returning users can complete it faster.

**Applies to scored gate:**
- **Reflex (−10):** A primary task requires more than 3 steps where 2 would serve the same goal.
- **Reflex (−10):** A control's label does not predict its effect. The user cannot know what will
  happen before they click.
- **Reflex (−5):** A user who makes an error cannot easily undo it or correct it without losing
  their previous work.
- **Floor:** A primary task has no discernible entry point on the surface.

**Check in the layers diagnostic (04):** Layer 6 (interaction structure) must confirm the primary
task is completable in a reasonable number of steps before the prototype is built.

### 6.2 Accessibility

Every user can access and use the application, including users with visual, motor, auditory,
or cognitive disabilities.

**Applies to scored gate:** All items in Part 1 §1.5 (WCAG 2.2 AA) are Floor findings. In
addition:

- **Floor:** Semantic HTML is not used (a clickable `<div>` where a `<button>` belongs; a
  visual heading that is not an `<h>` element).
- **Reflex (−10):** Text resize at 200% browser zoom causes layout breakage (overflow, clipped
  content, or completely hidden elements).
- **Reflex (−5):** Touch targets on mobile are below 44×44 pt (see Part 4 §4.3).

**Check in anti-slop-guard:** After the tell scan, run a targeted accessibility pass: contrast,
focus rings, semantic structure, keyboard path to the primary action.

### 6.3 Desirability

The surface is visually coherent, emotionally resonant, and pleasurable to look at. It
communicates the product's character. The owner would be proud to show it to a customer.

**This dimension is what the slop tell catalog (01) primarily addresses.** A surface with
named tells fails desirability: it communicates "made by default," not "designed for this."

**Applies to scored gate:**
- Every named tell from 01-slop-tell-catalog.md is a failure of desirability.
- **Reflex (−10):** The surface has no visual personality. Every element (color, type, radius,
  spacing) is set to the nearest default and nothing distinguishes this product from any other
  product using the same component library.
- **Floor:** The surface looks visually broken — misaligned elements, text overflowing its
  container, images at wrong aspect ratios.

**Check:** After the tell scan, ask: "Would the owner be confident showing this to their most
critical potential customer?" If the answer is no, name the reason.

### 6.4 Findability

Users can locate information and complete tasks quickly. Navigation is predictable. Labels
match mental models.

**Applies to scored gate:**
- **Reflex (−10):** A user looking for a specific function cannot predict which navigation item
  it lives under. The label does not match the function name.
- **Reflex (−10):** A view has no obvious way back to the previous step or parent context.
- **Reflex (−5):** Search or filter is absent on a view that presents more than 10 items of the
  same type (users need to scan or search; browsing all 10+ items is not findability).

**Check in IA step (1c-structure):** Every view in the screen list (`phase.py screen add <name> --surface`, kept in `design/state.json`) has a navigation path from
the previous view and a label that matches the domain object it manages (from the layers
diagnostic Layer 2 vocabulary). A view with an arbitrary label fails findability.

### 6.5 Credibility

The surface communicates trustworthiness. The product means what it says and does what it
promises. The design signals care, accuracy, and reliability.

**Applies to scored gate:**
- **Floor:** The surface contains invented statistics ("Join 10,000+ users") with no source,
  or testimonials with no attribution. See 01-slop-tell-catalog.md §Category 5.
- **Reflex (−15):** Domain-realistic data is absent (placeholder text, "Feature 1," Lorem ipsum).
  A surface with fake data reads as a demo, not a product.
- **Reflex (−10):** An error state blames the user ("Invalid input") instead of naming the
  specific problem ("Email address must include @").
- **Reflex (−5):** A legal surface (imprint, privacy policy, terms) is visually inconsistent
  with the rest of the product — different type, different spacing, different colors. Inconsistency
  on legal pages signals that the product does not take its legal obligations seriously.

**Check in anti-slop-guard:** Any invented fact, unattributed testimonial, or placeholder
content is a Floor finding regardless of visual quality.

---

## Integration in the scored gate

These checks extend `03-scored-design-gate.md`. When scoring a surface:

1. Apply all Part 1 checks (every surface).
2. Identify the declared surface type from the screen list (`phase.py screen add <name> --surface`, kept in `design/state.json`).
3. Apply the matching Part 2–5 checks for that surface type.
4. Add deductions to the base score from `03-scored-design-gate.md`.
5. Any Floor finding from Parts 1–5 blocks the score calculation.

The combined score must be ≥80 before presentation. Surface-specific deductions apply on top
of the base deductions in the scored gate document.

## Integration in dispatch briefs

The step file for each surface phase mandates reading this document alongside
01-slop-tell-catalog.md and 03-scored-design-gate.md. The anti-slop-guard reads all three
before computing the score for any designed surface.
