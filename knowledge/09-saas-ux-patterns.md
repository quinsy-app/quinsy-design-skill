# Design Knowledge — SaaS and Web Application UX Patterns

> **Method, not a default.** The examples, names, rates and screens in this file belong to other products. Take the shape. Take nouns, numbers and screens from `design/world.md` and the user's own decisions. Never import a rate or threshold from this file as a fact about this product; write `not measured` instead.
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (`design/blend/definition.md`) and `design/tokens.css`. The example numbers in this file are illustrations — never import them as facts about the product.

> Method, not specimen. The examples below come from other products and are not defaults for this project. Load this file only
> when `forge/docs/objects/index.html (Quinsy Forge only, not part of this skill)` names an account, a setting or an onboarding object. Names, groups and screens come from
> `forge/docs/language/index.html (Quinsy Forge only, not part of this skill)` and `forge/docs/objects/index.html (Quinsy Forge only, not part of this skill)`.

## Onboarding

The first session sets the user's expectations for the entire product. Every step of
onboarding must move the user toward the activation event — the moment they first
experience the product's core value.

**Activation event:** define it before designing onboarding. It is the first moment the person gets the
outcome named on `forge/docs/job/index.html (Quinsy Forge only, not part of this skill)`, stated as one observable event. Onboarding ends at the activation event,
not at account creation.

**Minimal viable onboarding:**
1. Remove every step that is not required to reach the activation event
2. Delay everything that can be deferred (profile photo, notification settings, integrations)
3. Provide a filled example that the user can interact with immediately

**Progress:** show the user where they are. A step indicator ("Step 2 of 4") reduces
abandonment. A percentage bar is acceptable; "almost done" without a number is not.

## Empty state design

An empty state is not an error — it is an invitation. The user has arrived at a surface
that does not yet have content. The design answers: what goes here, why it matters, and
how to add the first item.

**Three-part structure:**
1. **Object name:** name the thing that is missing ("No devices registered")
2. **Value statement:** describe what having it enables ("Register a device to use your license offline")
3. **Call to action:** one specific action to add the first item ("Register a device →")

**First-run vs returning empty:** a user who has never added an item needs encouragement
and explanation. A user who deleted all their items knows what belongs here and needs
only the action. These are different designs.

## Settings page

Settings pages are not dumping grounds for everything the user can configure. They are
organized by the user's mental model, not by the system's architecture.

**Grouping principle:** group settings by user task ("How the product notifies me") not
by system concept ("Notification events" listing every event type alphabetically).

**Common groups that work:**
- Profile & account (what others see, authentication)
- Notifications (when and how to reach me)
- Integrations (connecting other tools)
- Billing & plan (what I'm paying for)
- Security (sessions, devices, 2FA)
- Danger zone (delete account, destructive actions) — always last, always visually separated

## Notifications hierarchy

| Channel | Use for | When NOT to use |
|---|---|---|
| In-app badge | Activity that happened since the user last logged in | Real-time, high-urgency events |
| Toast | Confirmation of an action the user just took | Long messages, messages requiring decisions |
| Email | Digest of important events, account security | Real-time, transient feedback |
| Browser push (if granted) | Genuinely time-sensitive events (a request needing response) | Marketing, low-urgency updates |

**Rule:** match channel to urgency and reversibility. A toast for "Your export is ready"
is appropriate. An email for the same thing is excessive. A browser push is intrusive.

## Multi-tenancy UI patterns

A user who belongs to more than one organization or workspace needs:
1. **Clear context indicator:** which workspace am I in right now? Always visible in the header.
2. **Easy switching:** the workspace switcher is accessible from the header, not buried in settings.
3. **Context confirmation for destructive actions:** "Delete from [WorkspaceName]?" — name the workspace.

**Anti-pattern:** showing data from the wrong workspace because the context switch failed.
Every data-fetching action must carry the active tenant ID server-side, never trusting
the client to supply it.

## Trial-to-paid conversion

**When to show upgrade prompts:** after the user reaches a natural limit (run out of
credits, hit a feature gate), or after they have experienced the product's core value.
Never before.

**Feature preview pattern:** show what the feature does with a lock overlay and an
upgrade CTA. Let the user see the shape of the feature before the wall.

**What NOT to do:** full-page upgrade walls before the user has seen the product.
Pricing modals on the first login. Countdown timers that create false urgency.

## Standards delta 2026 (supplements — full context in 13-standards-delta.md)

The base content above stands. These additions name what changed since it
was written; sources and the verify-before-verdict duty live in
13-standards-delta.md.

- target size floors on header/settings controls (24x24, 2.5.8)
- drag-and-drop needs single-pointer alternatives (2.5.7)
- onboarding animations respect reduced-motion
- container queries for master-detail grouping
