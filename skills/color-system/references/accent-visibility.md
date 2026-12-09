# Accent visibility: an accent the owner cannot see is not an accent

Added 2026-12 from the standalone design skill probe. A dark, low-chroma green
(OKLCH L 0.43, C 0.065) was the only accent of an approved board; the owner saw
no accent at all ("an accent colour is missing"). It read as a second dark
neutral. This reference adds a check; the palette steps, the contrast rules and
the accent share law of this skill stay as they are.

## Test (before the owner sees the palette)

1. **Strength.** The accent's OKLCH chroma is about 0.10 or more, or its
   lightness is at least 0.25 away from the ink colour. If neither holds, it is a
   neutral with a tint, not an accent: keep it as a ground or brand colour and
   find a signal colour.
2. **One meaning.** Write down what the accent means (for example "now", "the one
   action", "live"). A second meaning is a finding; a warning or success colour
   never shares its hue family.
3. **Count, not only area.** On the render, count accent marks per viewport, one
   per connected area. The share law can pass while a viewport carries too many
   marks; name the cap with the palette (the probe used at most 3).
4. **Fill or text.** If the accent fails 3:1 on the light ground, it is used only
   as a fill with ink text on it, never as text.

## Where it is recorded

The palette's rationale names the accent's chroma, its lightness distance to ink,
its one meaning and the mark cap. The critic checks all four.
