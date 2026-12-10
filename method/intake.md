# Intake

## 1. Product questions (before any picture)

Write the answers into `design/product.md` with the headings `Users`, `Job`, `Positioning`, `Object`, and optionally `Evidence`,
`Constraints`, `Brand commitments`. Ask at most three questions in one message, assert what the brief already says and
invite correction instead of dumping a questionnaire:

1. Who uses this, in what situation, and what job are they trying to get done on this surface?
2. What does the product make possible that a neighbouring product could not truthfully claim?
3. What real evidence, content, names and numbers exist, and what must stay untouched?

`Object` is the tangible thing the product makes, keeps or moves (a receipt, a log, a jar, a route, a plan), with one
real fact about it. You can usually infer it from the answers. Name it and let the owner correct you. The pages are
built around it (method/composition.md).

Rules: never ask about looks, colours, fonts or feel here (references answer that, step 2). Mark what you inferred as
inferred. Do not invent testimonials, prices or statistics; unknown facts are written as open questions. `phase.py`
refuses a `product.md` whose three core sections are thin, because every later gate (job lens of the critic, story
beats, the first-viewport thesis) reads it.

## 2. Reference intake

Ask once, in one short message, before any design work:

1. "Send me 3 to 5 images or short videos of how your product should FEEL. Anything counts: screenshots or
   screen recordings of sites or apps, photos, posters, packaging, rooms, objects, artworks. At least two should
   NOT be websites or apps like yours."
2. "And 1 or 2 images of what it must NOT look like."
3. "Do you already have a logo, fonts, colours or photos? Those stay as they are."
4. Optional: one sentence per image on what they like about it.

Rules:
- Brand assets the user owns are LOCKED: they override the matching blend slots.
- A reference is a mood source, never an asset source. Its pixels, logos, photos and text never appear on a
  page (test: would a viewer recognise the reference inside the page? then it is extraction = reject).
- A reference that is a live product UI teaches mechanics (control recipe, density, rhythm), never its
  layout skeleton or brand marks.
- If the user sends nothing: propose three written moods (each: one-word vibe, palette in words, type voice,
  one material, one composition device), let the user pick, and say plainly that references give a stronger
  and more own result.
- A video is one reference: turn it into stills with `tools/video_frames.py` and read them together. A user who
  sends recordings is telling you that motion matters: carry it into the blend's motion vocabulary.
- References from the product's own category teach its default. If most of them are pages like the product's own
  (for example five AI-tool landing pages), ask once for two from outside it. Then write
  `design/refs/category-default.md`: what a typical page of this category looks like. That page is the counter-example
  for the variants and the board. If the owner insists on their set: `phase.py waive refs.genre --reason "<their words>"`.
- Many references are fine; the blend still takes ONE skeleton and ONE intruder, the rest donate single rows.
- If the references contradict each other (e.g. calm print + neon rave), do not average them: that is what the
  blend roles are for (method/blend.md). Ask only if two references fight for the skeleton role.
