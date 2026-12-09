---
name: copywriting-baseline
description: "Write UI labels, buttons, empty states, validation errors, onboarding prompts, and product landing copy with verb-first actions, domain nouns, constructive error recovery, and sentence case. Use when writing any user-facing text in a product interface or landing page. Do not use: do not use for legal, privacy, or compliance text; those have their own skills."
metadata:
  status: curated
  source: quinsy-forge
---

# Copywriting & Verbal Craft Baseline

## Principle

Product copy is a functional surface, not decoration. A button that names the exact outcome it produces, an error
message that tells the user what to do next, and a landing page that leads with the real mechanism all reduce support
load and build trust. Vague, generic, or hype-driven copy is a usability defect with the same severity as a broken
layout.

## When to Load

- Whenever authoring or reviewing UI labels, buttons, menus, or navigation text.
- Whenever writing empty states, validation errors, or onboarding prompts.
- Whenever drafting landing page, pricing, or persuasive marketing copy.
- Load `references/voice-and-banned-lexicon.md` for the full banned-word list and worked before/after examples.

## Rules

A number is a pin, a sentence in `forge/docs/idea.md (Quinsy Forge only, not part of this skill)`, the words `not measured`, or `[src: <id or url>, <YYYY-MM-DD>]` in the same sentence.

- Load `../../knowledge/11-microcopy-patterns.md` when writing or reviewing UI microcopy (method, not defaults).

### 1. Verb Plus Domain Noun on Every Action
Buttons and action labels name the exact domain outcome, for example "Export March ledger" or "Revoke API key", never
generic fillers like "Submit", "Continue", "Get started", or "Click here". The user should know what will happen
before they click, without reading surrounding context.

### 2. Three-Part Constructive Errors
Every validation or runtime error states what failed, why it failed in terms the user understands, and the immediate
recovery action. The error preserves every character the user already typed; no form ever clears on a failed
submission.

### 3. Mechanism Over Hype
On persuasive pages, lead with the concrete workflow bottleneck and the exact product mechanism that resolves it.
Strip every word on the banned lexicon list rather than softening it; a rewritten hype word is still hype.

### 4. Honest Scarcity and Proof Only
Never invent testimonials, star counts, benchmark multipliers, or countdown timers. Cite real cohort limits such as
"first 100 licences" and reproducible measurements only. An unverifiable claim is removed, not toned down.

### 5. Sentence Case and Zero Emojis
Use natural sentence case across headings, navigation, table headers, and form labels. No emoji appears anywhere in
product copy, per `../../rules/copy/no-emojis.md`.

### 6. One Idea Per Sentence in Interface Text
Interface copy, especially tooltips and helper text, carries one idea per sentence. A tooltip that explains two
unrelated things is split into two separate pieces of copy placed where each is relevant.

### 7. One Voice, Platform-Appropriate Density Across Every Archetype
The brand's voice (verb-first, honest, zero-hype) stays identical across a `webapp`, `mobile-app`,
`desktop-app`, `browser-extension`, or `cli-or-library` surface, but the density and register adapt to the
surface: a watch complication gets a two-to-four-word fragment, a CLI's stderr error follows
`engineering/headless-interface-conventions` Rule 5 (actionable, terse, no punctuation flourish), and a desktop
menu item follows that platform's standard menu naming (`design/native-desktop-conventions` Rule 1) instead of
the product's own casual button phrasing. Never port a webapp's full three-part error sentence verbatim onto a
watch face or a single-line CLI stderr message; keep the same three facts, compressed to the surface's budget.

## Procedure

1. Edit the strings in the source file the ticket changes. That file is the deliverable. Identify the user's goal at this exact screen and draft the action label as a verb plus the domain noun it affects. A button label is the action the user expects to run. Changing the verb changes that action.
2. Write the error message in three parts: what failed, why, and the recovery action, keeping the user's input intact. An error is the recovery. Changing it changes what the user tries next. Where `../../rules/copy/01-copy-standards.md` shows two parts, keep the reason between the failure and the fix.
3. For persuasive copy, state the concrete bottleneck first and the specific mechanism second, before any outcome claim.
4. Check every number, quote, and scarcity claim against a real source; remove any that cannot be verified.
5. Run `python3 ../../anti-slop/scripts/slop_scan.py` on the changed files. It catches a subset of the banned list. Then match the rest of `references/voice-and-banned-lexicon.md` by reading, and fix every remaining banned term.
6. For a non-webapp archetype, compress the same three error facts (what, why, recovery) to the surface's
   density budget instead of reusing the webapp sentence verbatim.

## Done Evidence

- The changed strings are in the source file the ticket names, and every action label pairs a verb with a specific domain noun for that screen's function. A one-word verb is enough only when that screen has a single action and the object is the page.
- Every error message in the changed surface includes all three required parts and preserves user input in tests.
- A lexicon scan of the new copy returns zero matches against the banned word list.
- A non-webapp surface's error text carries the same three facts as its webapp equivalent, compressed to that surface's density budget, not simply truncated mid-sentence.

## Anti-Patterns (Forbidden vs Required)

**Forbidden:**
- A button labeled "Submit" on a form that creates an invoice.
- An error reading "Something went wrong" with no cause or recovery step.
- A landing headline claiming "Join 10,000+ happy customers" with no verifiable source.
- A CLI stderr message reusing a webapp's full three-sentence error paragraph instead of a terse, actionable line.

**Required Instead:**
- A button labeled "Create invoice" that matches the exact action performed.
- An error reading "Invoice total must be positive. Enter an amount greater than zero to continue." with the form intact.
- A landing headline naming the real bottleneck: "Stop re-keying the March ledger by hand."
- A CLI stderr line such as "invoice total must be > 0 (got -4.20)" carrying the same three facts in one line.

## Failure Modes

- Copy that passes a lexicon scan but still reads as vague because the action verb was kept generic while the banned
  noun was simply swapped out.
- An error message that names the problem correctly but omits the recovery action, leaving the user stuck.
- A watch-app notification truncated mid-word because the webapp's full sentence was ported over without compressing it to the surface's actual character budget.

## On-Demand References

- Read `references/copy-review-checklist.md` before reviewing any surface's copy for completeness and quality.
- Read `references/source.md` for the public error and command-label standard.
- Read `../../rules/copy/01-copy-standards.md` before writing a label, an error, an empty state, or a confirmation.
- Read `../../knowledge/11-microcopy-patterns.md` when the string is an empty state, a confirmation, or a tooltip and the rule does not settle the shape.
- Read `references/golden.md` and `references/negative.md` before drafting a button, an empty state, an error and one claim; the deliverable must be closer to the golden shape than to the negative, and the critic names the sentence that decides it.
