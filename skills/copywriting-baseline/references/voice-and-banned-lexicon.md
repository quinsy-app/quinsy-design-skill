# Brand Voice Matrix & Global Banned AI Slop Lexicon

Load trigger: read whenever writing or reviewing landing pages, onboarding flows, UI button/label strings, empty states,
or validation error messages (`copy/copywriting-baseline`).

## 1. Surface-Specific Copy Discipline Matrix

| Surface | Goal | Sentence Shape | Forbidden Failure |
|---|---|---|---|
| **Landing / Pricing (`Persuade`)** | Prove specific mechanism & switching value | Problem -> Concrete Mechanism -> Verifiable Proof -> Clear Action | Unfalsifiable superlatives (`"revolutionary AI platform"`) |
| **App Controls & Nav (`Operate`)** | Instant recognition (`< 1s` scan) | `Verb + Domain Noun` (`"Seal voucher"`, `"Create webhook"`) | Vague verbs (`"Submit"`, `"Continue"`, `"Manage"`, `"Go"`) |
| **Empty States** | Explain why empty + offer one direct start action | Plain factual headline + 1-sentence benefit + Primary CTA | Negative blame (`"No data found!"`) or dead-end blank boxes |
| **Validation & System Errors** | Preserve input + unblock user immediately | `(1) What failed` + `(2) Reason` + `(3) Exact fix action` | Raw HTTP/SQL codes (`"Error 500"`, `"Invalid input"`) |

## 2. Globally Banned AI Hype Vocabulary (`QF-DG-13`)

Never emit these words in product UI, landing copy, or documentation:
- **Verbs:** `supercharge`, `unleash`, `unlock`, `elevate`, `delve`, `empower`, `harness`, `revolutionize`, `skyrocket`, `streamline`
- **Adjectives/Nouns:** `seamless`, `seamlessly`, `effortless`, `game-changer`, `next-gen`, `cutting-edge`, `world-class`, `magic`, `magical`, `tapestry`, `synergy`
- **Punctuation Slop in App Controls:** em-dash chains (`—`), middle-dot soup (`A · B · C`), glued ASCII arrows on buttons (`Get started ->`), and all emojis (`no-emojis.md`).

## 3. The Logo-Off Attribution Test

Cover the brand name and logo on the screen. If the remaining headings, button labels, and empty-state phrasing could belong
to any generic SaaS template in the category, rewrite using the product's authentic domain nouns (e.g. `voucher`, `mandate`,
`settlement batch`, `ledger` instead of `item`, `record`, `thing`).
