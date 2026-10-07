---
name: code-composition
description: >-
  Compose code through coherent concerns, meaningful protocols, and complete dependency contracts.
  Apply when designing or changing module boundaries, interfaces, composition, or abstractions.
disable-model-invocation: true
metadata:
  kind: principle
---

# Code Composition

Decide how operations and transformers are built from parts.
Start from existing boundaries and established contracts. Prefer reuse or extension before new code.
Composition is recursive; revisit correctness when it discovers another authority or lifetime.

A **concern** is one unit of decomposition: one coherent piece of knowledge or authority.
A **level** is its altitude in the flow; avoid overloading an implementation target's term
for dependency provision.

Concern, protocol, and boundary are the mental model.
Identify the protocol and established facts at each boundary.
Refactor mechanisms while preserving binding guarantees; a required protocol fact or policy
is part of the contract, wherever it is recorded.
Artifact-writing procedures record these conclusions using the current format.

## 1. Trace the flow

```text
Request → ValidatedRequest → Plan → (OperationA, OperationB) → Result
```

Start from the slice's highest-level input, follow it to each effect or result.
A meaningful change in what a value *means* is a candidate boundary.

## 2. Name the concerns

```text
transformer   input A; returns B; may name an expected failure
              owns knowledge about how data is transformed

capability    input A; returns B; fails with named errors; needs capabilities
              owns authority — state, I/O, an external resource
```

If a concern's contract can't be stated as one clear input-to-output relationship,
it probably owns more than one concern.

## 3. Define protocols

```text
good protocol:
  has meaning independent of its producer
  carries facts already established upstream
  is immutable
  can't normally be constructed invalid
```

Don't reduce a strong protocol value back to a primitive and make a downstream concern
rediscover the same facts.

## 4. Compose the whole contract, not just the output

```text
input A
returns B          success value: the protocol
fails Failures     translate into the next level's vocabulary
needs Capabilities union requirements across composed concerns
```

```text
Provider429 | SocketFailure   →   SendFailed   →   NotificationFailed
```

Don't let a lower concern's failure leak upward untranslated when the caller doesn't need
the detail. Preserve the underlying cause for diagnosis.

## 5. Preserve closure

```text
composite { input A; returns C; fails Failures; needs Capabilities }
     same four channels as a primitive concern?
        │ yes                    │ no
        ▼                        ▼
  usable as one concern     something is still leaking —
  by a higher composition    fix the boundary
```

## 6. Keep policy at the composition site

```text
params  = encode(...)
message = buildMessage(params)
gas     = estimateGas(message)
step    = buildStep(call, gas)
```

Each concern hides *how* its own step works.
The caller keeps ordering, branching, and retry/fallback policy visible.
Don't add a helper only to remove repeated syntax.

Make that ordering and branching explicit at the composition site.

## 7. Put each fact in exactly one place

```text
wire encoding rule    → protocol encoder
storage schema        → repository
UI dialog state       → UI
```

Nothing above the concern that owns a fact should need its hidden implementation knowledge.
Expose established facts through the protocol when callers need them.

## 8. Respect protocol altitude

```text
UI → DomainCommand → Plan → ChainAction → CallData     correct
UI ─────────────────────────────────────→ CallData     wrong — skips two levels
```

A value appearing far above the level where it means something usually marks a missing boundary.
These levels describe the example; do not add layers merely to reproduce its shape.

## 9. Promote deliberately

```text
promote only if:  reused | enforces a binding claim | independently
                   testable | must seal off implementation
                   knowledge

not a reason:      "these lines repeat"
```

## 10. Plan vs. execute

```text
Command → Planner → Plan → Runner → Execution
```

Only when representing work as data gives real value: inspection, testing without side effects,
simulation, retry, reordering, an alternate runtime. Otherwise perform the effect directly.

## 11. Description vs. runtime state

```text
PlannedStep { id, action, presentation }     immutable — what should happen
StepState   { id, status, result }           mutable — what has happened
```

Split a protocol when its parts have independent responsibilities or lifetimes.

## 12. Test each boundary

```text
replacement  can the implementation change without changing callers?
knowledge    does the caller know anything only the implementation needs?
control      did the boundary take away ordering/branching the caller needed?
protocol     can the consumer understand the value without knowing how it was made?
closure      can the composite be a primitive one level up?
facts        what does the protocol carry — can a caller construct an invalid one?
altitude     is this value above or below the level where it means something?
```

## When composition discovers another owner

```text
naming a capability concern
        │
        ▼
new state authority or independent resource lifetime?
        │ yes
        ▼
Revisit ownership and correctness;
then resume against the owner's public operations.
```

Apply [code-correctness](../code-correctness/SKILL.md) to establish the new owner's invariants,
operations, and lifetime before composition resumes.
