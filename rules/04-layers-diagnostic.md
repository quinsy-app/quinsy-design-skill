# Layers Diagnostic — Systematic Product Foundation Quality Check


## The diagnosis problem

Product failures that look like design problems are often conceptual-model problems. The UI is
ambiguous because the objects it represents are ambiguous. The navigation is wrong because the
domain is poorly understood. Fixing the wireframes does not fix the foundation.

A weak layer is repaired or explicitly waived before the layer above it is offered as a choice. The waiver lives in `forge/docs/layers/log.md (Quinsy Forge only, not part of this skill)`. The diagnostic no longer pretends to block Gate A. Gate A is the charter, and it happens before these files exist. The stop is the foundation gate at the end of Step 1a, enforced by `layer_check.py`.

Layer 2 is the domain glossary. Layer 5 is the conceptual model. Do not swap those numbers.

## The seven layers (original)

The layers have logical dependency. Each layer is a foundation for the one above it.

```
Problem space:
  Layer 1 — Observed behaviour     (what real users actually do, in their words)
  Layer 2 — The domain             (the objects, relationships, states, vocabulary)
  Layer 3 — User needs             (jobs to be done: needs, pains, desires)

Solution space:
  Layer 4 — Product and service strategy  (what to build, for whom, at what price)
  Layer 5 — Conceptual model       (the objects the product manages)
  Layer 6 — Interaction structure  (the screens and flows)
  Layer 7 — Surface                (what it looks like)
```

**The most neglected layer is always Layer 5 — the conceptual model.** When this is weak, every
downstream decision is arbitrary.

## Layer 5 — Conceptual model in detail

The conceptual model is: the objects the product works with, their states, their relationships,
and the vocabulary the product uses to name them. It is not a database schema. It is not a
sitemap. It is the mental model the user builds to understand the product.

**Example — a license delivery service:**
- Objects: Account, Device, Entitlement, Download, Payment
- Account states: active, suspended, refunded
- Device states: registered, removed, replaced
- Entitlement states: active, expired, module-level, base-level
- Key relationships: an Account has many Devices, an Account has one or more Entitlements,
  a Device activates against an Entitlement, a Download is consumed by a Device

If the product refers to "license key" in some places and "entitlement" in others, the user
builds two different mental models. The domain vocabulary must be consistent.

## Layer diagnostic checklist (runs at step 1a)

After the PRD distillation map is complete, the product-manager runs this diagnostic:

**Layer 1 — Observed behaviour**
- Do we have specific user quotes about the problem this product solves?
- Are the pains dated and sourced (not invented)?
- Do we know what users currently do instead of this product?

**Layer 2 — The domain**
- Have we listed the domain nouns (the objects this product manages)?
- Do we have a glossary of terms the product will use?
- Are there vocabulary conflicts in the PRD (same thing called two names)?

**Layer 3 — User needs**
- Can we state the primary job in one sentence from the user's perspective?
- Do we know the trigger: what happens right before the user reaches for this product?
- Do we know the barrier: what would stop the user from completing the job?

**Layer 5 — Conceptual model (always check this explicitly)**
- What are the objects the product manages? (List them.)
- What are the states each object can be in? (List them.)
- What are the relationships between objects? (Diagram or prose.)
- Is the vocabulary consistent across the PRD and the team?
- Does the user ever need to understand an object they cannot see? (This is a design risk.)

**Layer 6 — Interaction structure (early check)**
- Can the primary job be completed in three steps or fewer?
- Is there a screen for each object the user needs to manage?
- Are the entry points to each screen obvious from the previous screen?

## Output

The diagnostic produces the canonical files in `forge/docs/rules/product/03-layer-artifacts.md (Quinsy Forge only, not part of this skill)`. A paragraph in a working note is scratch.

A weak Layer 5 blocks the foundation gate. The objects page and `forge/docs/layers/05-conceptual-model.md (Quinsy Forge only, not part of this skill)` are that model. Architecture does not start until the model is stated there, or the owner has waived it in `log.md`. The domain page after architecture draws the same objects. It does not rename them. Layer 6 is the structure, the journeys, and the experience pages. Layer 7 is the brand, the catalog, the design spec, and the screens.

## Integration in quinsy-forge

At step 1a, after the PRD distillation map, the product-manager adds: "Run the layers
diagnostic. Flag any layer below Layer 6 that is weak. Record the finding in the distillation
map under `## Layers diagnostic`."

At step 1b (architecture round), the architect reads the layers diagnostic before proposing
stacks. A product with a weak conceptual model (Layer 5) produces an architecture with arbitrary
data models. The architect's Round 2 (data model) depends on the conceptual model being clear.

At step 1c-structure (IA and wireframes), the brand-designer starts with a domain noun harvest from the
layers diagnostic. Every screen is named from a domain object, not from a UI pattern.
("Invoice list" not "Dashboard." "Device manager" not "Settings.")
