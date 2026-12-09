---
name: storytelling
description: "Write the product's narrative for one audience in the shape of the Storytelling Canvas: theme, goal (know, feel, do, and the journey moment it is told in), sourced ingredients in a mix of kinds, three acts with one high point, before and after, one of the product's core messages as the core point, and the call to action, all in design/story/narratives.json as NAR-<audience>. Use before a marketing page is laid out: the customer narrative that the page beats tell (method/storytelling.md). Do not use: not for the screens' words (skills/copywriting-baseline)."
metadata:
  status: curated
  source: quinsy-design (standalone edition of the Quinsy Forge storytelling skill)
---

# Storytelling — One Narrative per Audience, Every Part Sourced

## Principle

A list of features convinces nobody; a story told to one person at one moment does. The narrative is that
story, written once per audience, usually the product's core customer. It is a source: the page beats and the
screens' words draw on it, so it says only what the project can prove. Method: the Storytelling Canvas (Design a Better Business, Creative Commons),
used as a method only; no template text.

## When to Load

- Step 4 of the skill, before the page beats of any marketing page (`method/storytelling.md`): the customer
  narrative into `design/story/narratives.json`.
- Read `references/golden.md` and `references/negative.md` before drafting; `references/narratives.example.json`
  shows the whole shape.

## Rules

### 1. One Audience, One Moment
`audience` is the id of a person listed in `design/world.md`. `goal.moment` names the moment (MOM-n, listed
in `design/world.md`) the customer hears the story in, usually a moment before the product (discover, compare, decide). A story for everyone is
a story for nobody.

### 2. The Goal Before the Story
`goal.know`, `goal.feel` and `goal.do`: what the audience knows, feels and does afterwards, one sentence each.
The call to action (`close`) is the `do` said to the audience.

### 3. Ingredients With Sources, Mixed
Each ingredient has its kind (fact, anecdote, example, argument, feeling, aha) and a source: a url with a date,
or the id of a pain, gain or job written in `design/world.md`. An ingredient the project cannot source is
marked as an assumption for the user to confirm. Mix at least three kinds, one of them a fact. A
feeling has a source too: the persona's fear or hope it answers.

### 4. Three Acts, One High Point
Set-up (the audience's world and its trouble), conflict (what is at stake, why it is still unsolved), resolution
(the product's turn and the world after). Exactly one act carries `climax: true`. `before` and `after` say the
audience's world without and with the product, in the audience's words.

### 5. The Core Point Is a Core Message
`key_message` is one MSG-n of the product's core messages in `design/world.md`, agreed with the user. A
narrative that needs a new message asks the user first.

### 6. The Page Follows the Source
The page beats (`method/storytelling.md`) tell the acts and the close. Change the narrative first, then the page.

## Procedure

1. Read `design/world.md` (offer, people with their pains, fears, hopes and words, core messages, moments before
   the product), the user's brief and the blend's persona.
2. Write the goal, then gather ingredients with sources, then the three acts, before and after, core point and close.
3. Check the JSON against `references/narratives.example.json`: every field filled, exactly one climax, at least
   three ingredient kinds with a fact among them, every ingredient sourced or marked as an assumption.

## Done Evidence

- `design/story/narratives.json` holds the customer narrative in the example's shape.
- The page beats of each marketing page follow its acts and close.

## Failure Modes

- The story is about the product, not about the audience at its moment.
- An ingredient sounds true and has no source; the page then repeats it.
- The page and the narrative drift apart after a change of the story.

Read `references/golden.md` and `references/negative.md` before writing; the deliverable must sit nearer the golden shape, and the critic names the sentence that decides.

Knowledge: `../../knowledge/15-brand-development.md`
