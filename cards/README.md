# Step cards

One card per step. `python3 tools/phase.py next` names the card for the step you are on: read that card and nothing
else. Each card points to the method file only for the detail you need. A small model that reads all of `method/` at once
loses the thread; a card is the step's whole job in under two hundred words.
