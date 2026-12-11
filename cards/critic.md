# Card: critic (for the reviewing agent, never the builder)
You are a fresh agent on another model that passed `preflight.py vision --role critic`.
1. Read skills/design-critic, product.md, the board contract and `python3 tools/lessons.py active`.
2. Look at every render of the screen with your vision.
3. Write `design/critic/<name>-r<N>.md`: first line `disposition: ship|fix|rebuild|recapture`, then numbered findings
   with element and file, then the `<!-- EVIDENCE` block: reviewer-model, `context: fresh`, one `saw: <png> sha256:<hash>`
   per render.
Rounds are bounded: after round 2 the owner decides.
