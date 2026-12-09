# Copy Rules — UI and Product Copy Standards

## Action labels (buttons, links, CTAs)

**Verb-first:** the label starts with a verb that names the action.
"Download guide", "Start trial", "Remove device" — not "Guide download", "Trial",
"Device removal".

**Domain nouns:** the verb is followed by the specific object it acts on. "Save changes"
is better than "Save". "Delete account" is better than "Delete". The object removes ambiguity
when multiple actions are visible.

**Sentence case:** "Get started" not "Get Started" not "GET STARTED". Exception: proper nouns.

**Forbidden button labels:**
- "Submit" — always name what is being submitted
- "Click here" — the link text names the destination
- "Learn more" — name what is being learned
- "OK" in a confirmation dialog — name what OK means in this context
- "Yes" / "No" — name the consequence

## Error messages

Error messages answer two questions: what failed, and what should the user do next.

**Required structure:** `[What failed] — [How to fix it]`

Examples:
- "Email address already has an account. Sign in instead, or use a different email."
- "Password must be at least 8 characters. Add more characters and try again."
- "Payment failed: the card was declined. Try a different card or contact your bank."

**Forbidden:**
- "An error occurred"
- "Something went wrong"
- "Invalid input" (name the field and the constraint)
- "Error 500" or any internal code visible to users
- Blaming language: "You entered an invalid email"

**Tone:** direct, specific, no apologies. The user wants to fix it, not hear sorry.

## Empty states

Empty states answer: what belongs here, and how do I add it.

**Required structure:** [Object name] — [Value of having them] — [How to add the first one]

Examples:
- "No devices registered yet. Register a device to start using your license offline."
- "No experiments running. Create an experiment to start measuring what works."

**Forbidden:**
- "No data"
- "Nothing here"
- "Empty" alone
- Generic illustrations without explanatory copy

**First-run vs. returning empty:** different copy. First-run explains the feature.
Returning empty (user deleted everything) acknowledges it and offers recovery.

## Loading states

Loading messages are specific to what is loading, not generic.

- "Loading your downloads..." not "Loading..."
- "Verifying your license..." not "Please wait..."
- "Connecting to payment provider..." not "Processing..."

If the operation takes more than 3 seconds, explain what is happening.

## Confirmation dialogs

Describe the consequence, not the action.

**Forbidden:**
- "Are you sure?"
- "Confirm" / "Cancel"

**Required:** Name the irreversible consequence in the dialog title.
"Remove this device? You will not be able to use your license on it until you register it again."
Confirm button: "Remove device". Cancel button: "Keep device".

## Tooltips and helper text

Tooltips appear on hover/focus. They are for clarification, not for essential information.
Essential information is visible by default.

Helper text (below an input field) is for format guidance: "YYYY-MM-DD" under a date field.
It is not a substitute for a label.

## Sentence case everywhere

All UI copy uses sentence case unless it is a proper noun (product name, company name).
"Manage your subscription", not "Manage Your Subscription".

Exception: navigation labels that are proper nouns by convention: "Dashboard", "Settings"
are acceptable.

## Numbers and formatting

Locale-aware formatting for numbers, dates, and currencies. Never hardcode date formats.
Use the user's locale for display. Store in UTC and ISO 8601 internally.

## Length limits

The machine limits for a slot line. button and title count words. error counts sentences. A project file forge/quality-project/1c-content.json (Quinsy Forge only, not part of this skill) may set limits only to a smaller number.

```json
{"button": 3, "error": 2, "title": 8}
```
