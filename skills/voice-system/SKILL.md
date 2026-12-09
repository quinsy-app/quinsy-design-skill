---
name: voice-system
description: "Build the voice craft of a brand system at specialist level: three or four voice principles each with a so and a not so, a tone matrix per situation (error, success, onboarding, empty, sales, legal), a word list to use and to avoid, the form of address, and at least twelve example lines on real screens of the product; then lint the UI copy against it. Use when step 1c-identity builds the voice of each brand proposal, and when the words step writes the UI copy. Do not use: do not use to write marketing slogans or to rename the product's nouns (the language page owns them)."
metadata:
  status: curated
  source: quinsy-forge
---

# Voice System — How the Product Speaks, in Every Situation

## Principle

A voice is not three adjectives. It is a set of principles a writer can follow on a bad day, a tone for each
situation the product meets, words it uses and words it refuses, and the form of address. The voice specialist
proves the voice on real screens of the product, so the owner hears it before any page is drawn, and the copy
lint holds every later page to it.

## When to Load

- Step 1c-identity, for each of the three brand proposals, after the creative brief and the language page.
- Step 1c-content, when the words fill the slots: the voice is the rule the lint reads.
- Read `references/golden.md` and `references/negative.md` before writing. The whole worked brand system is `forge/skills/design/brand-system/references/golden/brand-system.json (Quinsy Forge only, not part of this skill)` (the shelf ledger).

## LLM Model Routing

- **Model:** the builder model `../../method/models.md` names for the tool in use.
- The craft critic runs twice, in a fresh agent or session, on the critic model `../../method/models.md` names.

## Rules

### 1. Three or Four Principles
Each principle has a name, a sentence that follows it (`do`) and one that breaks it (`dont`), both on this
product's own nouns. A principle that fits any product is struck.

### 2. A Tone per Situation
Error, success, onboarding, empty, sales and legal each get a tone and an example. An error says what
happened and what to do next; a legal line is plain and complete.

### 3. Words to Use, Words to Avoid
The use list carries the product's nouns from the language page; the avoid list carries the category's
empty words and the nouns the product refuses. The copy lint reads the avoid list on every UI page.

### 4. One Form of Address
You, du, Sie, they or we: one, and the lint holds it. German products decide du or Sie in this step, not on
the first screen.

### 5. Twelve Lines on Real Screens
At least twelve example lines, each on a named screen of the product (home, loan, error, empty,
onboarding, pricing, legal, ...). A voice that was never tried on a screen is a wish.

### 6. Sentences Over Adjectives
The brand book shows sentences, not adjectives. "Friendly" says nothing; "Thanks, Jonas." says it.

## Critic Rubric

The craft critic answers each line with pass or fail and the value or sentence that decides it.

- Three or four principles, each on the product's own nouns.
- Each principle has a so and a not so.
- The tone matrix covers error, success, onboarding, empty, sales and legal.
- Every error example says what to do next.
- The use list carries the nouns of the language page.
- The avoid list carries the category's empty words.
- One form of address, held everywhere.
- Twelve lines, each on a named screen.
- No line blames the person.
- Numbers and dates are written the same way everywhere.
- The legal tone is plain and complete.
- The copy lint passes on every UI page that exists.
- The voice survives a swap test: with a competitor's name, the lines stop being true.

## Procedure

1. Read the creative brief, the language page and the persona's voice axes.
2. Write three or four principles with so and not so, on the product's nouns.
3. Write the tone matrix with one example per situation, then the word lists and the address.
4. Write twelve lines on named screens; read them aloud against the principles.
5. Read every line aloud against the principles and the word lists; run `../../anti-slop/scripts/slop_scan.py` on the pages once they exist.
6. Two critic rounds on another model; the voice page of the brand book shows principles, matrix and lines.

## Done Evidence

- `voice_check` passes, including the copy lint over the screens, content, UI and prototype pages.
- The voice page shows every principle, the tone matrix, the words and twelve lines.
- Two critic rounds on another model, the last one passing.

## Anti-Patterns (Forbidden vs Required)

**Forbidden:**
- "Our voice is friendly, professional and innovative."
- An error message that blames the person.
- Du on one screen and Sie on the next.

**Required Instead:**
- Principles with so and not so, a tone per situation, word lists the lint enforces, and lines on real screens.

## Failure Modes

- The error screens sound like a lawyer and the empty states like an advert, because nobody set a tone per situation.
- The words step reaches for seamless and leverage, and nothing stops it.
- The German version mixes du and Sie across screens.

Read `references/golden.md` and `references/negative.md` before writing; the deliverable must sit nearer the golden shape, and the critic names the sentence that decides.
