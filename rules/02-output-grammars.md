# Output Grammars — Surface-Specific Design Rules Before Brand Choices


## The core principle

The grammar of a surface — its density, hierarchy, CTA placement, motion posture, and
interaction model — is determined by what the visitor came to do. This is known before the brand
is chosen. Choosing a brand before choosing a grammar produces surfaces where the brand fights
the purpose.

A booking page that leads with the brand story makes the visitor work to find the booking form.
A data-dense tool that uses editorial spacing makes the user scroll for every task. The grammar
is not a visual preference; it is structural correctness.

## Eight grammars for quinsy-forge (original, derived from the product's surface types)

### 1. Marketing / Persuade

**When:** the visitor arrived via a link, search, or ad. They do not know the product well.
Their task is evaluation, not operation. They will leave if the page does not earn 10 seconds.

**Structural rules:**
- One message in the first viewport. Not three. One. What does this product do, and why does
  the visitor care?
- The CTA is in the first viewport. It may repeat after the most compelling proof.
- Section cadence is generous: 64–96px between bands. The visitor needs white space to process.
- Proof is specific: a screenshot of the real product, a real number, a real company. Not "10,000
  users" without a source; not an illustration instead of the product.
- Navigation is minimal. The visitor is not ready to explore; they are deciding.
- Motion is optional. A static page is valid. If motion is used, it is one element, it arrives
  once, and it serves the message. It does not loop. It does not play while the visitor is reading.

**Anti-patterns:**
- Six feature sections of equal importance. Pick three.
- A "how it works" section that describes the agent's internal process rather than the visitor's
  experience.
- Social proof that is not attributed (no company name, no person, no context).
- A footer newsletter sign-up when the product's conversion model is purchase, not email.

### 2. Webapp / Operate

**When:** the visitor is a user who knows the product. Their task is to do something: submit,
review, approve, search, or configure. They measure the product by how quickly they can complete
their task.

**Structural rules:**
- The primary action is immediately visible and reachable. Not behind a scroll.
- Chrome is minimal: a persistent navigation, a header identifying the current view. Nothing else
  that does not serve the task.
- Density matches the task: a form is standard density; a data table is compact density.
- States are complete: every interactive element has hover, focus, active, disabled, loading, and
  error states. Missing states make the product feel unfinished.
- Empty states are designed: a list with no items has a message and a way to add the first item.

**Anti-patterns:**
- A marketing hero on the dashboard. The user logged in to do work, not to be sold to.
- Animation that delays interaction. If a button's loading state blocks the UI for more than
  200ms without explanation, the user assumes something is broken.
- Six accent colors in a UI that processes financial data. Color must be reserved for status.

### 3. Dense data / Operate (dense)

**When:** the user monitors, compares, or analyzes. The task is to extract a value or a pattern
from a large information set. Speed of scanning is the primary UX metric.

**Structural rules:**
- Compact density: 32–40px row height. Standard density wastes screen space the user needs.
- Tabular numbers: all numerics in a monospaced column, right-aligned, with a consistent unit.
- Color is status only: red for error, amber for warning, green for success, grey for neutral.
  No decorative color. The user reads color as information.
- Minimal chrome: the data is the product. Navigation, headers, and sidebars take as little
  space as the task allows.
- Sorts, filters, and search are always accessible. The user's most common action is re-slicing
  the data.

**Anti-patterns:**
- Charts that replace tables. Charts summarize; tables allow the user to find the specific value.
  For dense data surfaces, offer both.
- Animation on row updates. If 50 rows change at once, animating each one is motion torture.
- Cards for inventory. Cards hide the second column. Rows show it.

### 4. Read / Editorial

**When:** the visitor came to read something: a document, an article, documentation, a guide.
Their task is sustained reading. Comfort and legibility are the primary UX metrics.

**Structural rules:**
- Measure: 62–72ch. A wider column forces the eye to travel too far between lines.
- Line height: 1.6 minimum. The eye needs to find the next line.
- Generous paragraph spacing: 1.5× the line height.
- Navigation anchors the reader within a long document: a sticky table of contents, clear
  section headings, and an obvious way to return to the top.
- Motion: none. The visitor is reading. Motion is a distraction, not a signal.

**Anti-patterns:**
- A marketing hero at the top of a documentation page. The reader came to read, not to be sold.
- Tight line height for display-size text. Display text needs MORE line height, not less.
- Justified text. The uneven word spacing in justified text is harder to read in long form.

### 5. Product portal / Operate (account)

**When:** the user manages their own account: licenses, settings, billing, devices, downloads.
The task is episodic: they come infrequently, with a specific thing to do, and they leave.
Trust and clarity are the primary UX metrics.

**Structural rules:**
- One screen, no navigation. The portal is not a mini-app; it is a service counter. The user
  arrives with one question; the page answers it.
- Every action has an explicit consequence stated in the present tense: "This will remove the
  device." Not "Are you sure?"
- Destructive actions are separated from constructive ones: not in a grid of equal buttons.
- State is explicit: the current plan, the current seat count, the current device list. The
  user should never have to wonder what state they are in.

**Anti-patterns:**
- A sidebar navigation that implies depth. The portal has two or three things; a sidebar says
  there are twenty.
- Pricing on the portal landing. The user already paid; showing pricing feels like an upsell
  ambush.

### 6. Mobile app / Operate (mobile)

**When:** the user is on a phone. Touch targets, one-thumb reach, and scroll inertia define the
interaction model. Screen real estate is 25% of a desktop viewport.

**Structural rules:**
- Touch targets: 44px minimum. 48px preferred.
- One action per screen. The user cannot process a form with eight fields while holding a phone.
  Break long flows into steps.
- Bottom navigation for primary destinations (iOS convention); top navigation for back/breadcrumb.
- Swipe gestures supplement, never replace, button affordances.
- Font sizes: body minimum 16px. Below that, users pinch-zoom.

**Anti-patterns:**
- A desktop layout scaled down. Desktop layouts have hover states, wide tables, and secondary
  actions that all become unusable on a phone.
- Pull-to-refresh on a surface where the user did not expect it. It erases their scroll position.
- Bottom sheet that covers more than 60% of the screen. The user has lost their context.

### 7. Onboarding / Sequential

**When:** the user is new and needs to do a specific set of things in a specific order before
the product is useful. The task is linear completion, not exploration.

**Structural rules:**
- One question per step. The user knows exactly where they are and what they are being asked.
- Progress is visible: a step indicator, a percentage, or a simple "Step 2 of 4."
- The back action always works. The user should never lose their previous answers.
- The skip action is available where the step is optional. Never block a user on a step they
  cannot complete yet.
- The first step takes less than 30 seconds. If the user cannot experience the product's value
  within 2 minutes of their first visit, the onboarding is too long.

**Anti-patterns:**
- Six required fields on the first step. The user bails.
- A "personalize your experience" step before the user has experienced the product.
- Required payment before the user has seen any value.

### 8. AI product / Operate (conversational)

**When:** the user interacts with an AI through a chat or assistant interface. The interaction
model is turn-based: the user sends, the system responds. The primary UX metric is perceived
response quality and latency.

**Structural rules:**
- The input is always at the bottom, always focused, always obvious.
- The last message is always visible. The user should not have to scroll to see what the AI
  just said.
- Streaming responses render as they arrive. A blank wait followed by a full response feels
  broken; a streaming response feels alive.
- Empty state has an example prompt, not an empty text field. The user does not know what to ask;
  give them a starting point.
- Error states are specific: "I couldn't complete this because..." not "An error occurred."

**Anti-patterns:**
- A sidebar that takes 30% of the viewport on a phone. The conversation needs the space.
- Markdown rendering that shows raw `**bold**` asterisks. The rendering must match the input.
- A "clear conversation" button without confirmation. Chat history is precious.

## How to use grammars in quinsy-forge

At step 1a (product distillation), after the 7 concepts are confirmed, the product-manager
identifies the primary surface types from the IA: which of the 8 grammars applies to which view.

At step 1c-identity (brand intake), R1 starts with: "This is a [grammar] surface." The brand DNA
questions are then asked in the context of that grammar. A marketing page with the dense-data
grammar is a failure at the structural level before the brand is applied.

At step 1c-design-system (design system), the three haptic variants are built for the primary grammar.
Two variants of an enterprise-workbench morphology do not look like two variants of a
marketing-page morphology. Grammar determines what "different haptic" means.

At step 1c-prototype (prototype), the direction picker checks that the picked direction fits the
declared grammar. A prototype that uses editorial density for an operate-mode view is a grammar
violation, not a brand choice.
