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

Decide how functions, classes, and modules are built from coherent parts.
Start from existing boundaries and established contracts. Prefer reuse or extension before new code.
Composition is recursive: each part may itself be composed under the same rules.

- **Concern:** a conceptual responsibility used to decompose the system before choosing code.
- **Boundary:** a function, class, or module implementing a concern through a public contract.
- **Protocol:** a data shape with agreed meaning and established facts, shared across boundaries.
- **Level:** a depth of decomposition; a concern can be decomposed into smaller concerns.

```text
Concerns: Notification = Validation + Submission

Boundaries implementing those concerns:
Notification module {
  validateRecipient() --ValidRecipient--> Sender.submit()
  [validation]          [protocol]        [submission]
}
```

Decompose by concerns, translate them into code boundaries, and compose those boundaries.
Each boundary may itself compose smaller boundaries under the same rules.
ValidRecipient carries the fact that recipient format was checked.
Levels do not prescribe folders or code constructs.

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

Implement a concern as a function, class, or module boundary.
Several operations belong together when they serve the concern under the same authority.
State each operation's input, result, failures, and dependencies; do not force a module into
one input-to-output relationship.

| Concern     | Owns                                     |
|-------------|------------------------------------------|
| Transformer | Knowledge about how data is transformed  |
| Capability  | Authority over state, I/O, or a resource |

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
input    A
returns  B             success value: the protocol
fails    Failures      translate into the next level's vocabulary
needs    Capabilities  union requirements across composed concerns
```

```text
Provider429 | SocketFailure   →   SendFailed   →   NotificationFailed
```

Don't let a lower concern's failure leak upward untranslated when the caller doesn't need
the detail. Preserve the underlying cause for diagnosis.

## 5. Preserve closure

```text
composite
  input    A
  returns  C
  fails    Failures
  needs    Capabilities
same contract channels as its parts?
        │ yes                    │ no
        ▼                        ▼
usable as one concern      obligations still leak —
in the level above         fix the boundary
```

Expose the same contract channels at each level. A function has an operation contract;
a class or module may expose several, including relevant state and lifetime obligations.
Its consumer should not need to inspect the contracts of its internal parts.

See [composition examples](references/examples.md) for recursive boundaries and shared protocols.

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

## 7. Put each fact in exactly one place

```text
wire encoding rule    → protocol encoder
storage schema        → repository
UI dialog state       → UI
```

Nothing above the concern that owns a fact should need its hidden implementation knowledge.
Expose established facts through the protocol when callers need them.

## 8. Preserve protocol meaning

A protocol can be shared across modules and composition levels. Define it authoritatively once;
do not invent equivalent local shapes merely because boundaries sit at different levels.

```text
shared Receipt        -> used unchanged by submission, workflow, and audit boundaries
provider wire format  -> confined to the provider integration
```

Introduce another shape when meaning, established facts, or representation changes.
Sharing a protocol is useful; exposing hidden encoding or storage details is a boundary leak.

## 9. Promote deliberately

Promote a concern when it:

- Is reused.
- Enforces a binding claim.
- Has a meaningful public boundary that can be verified independently.
- Seals off implementation knowledge.

Repeated lines alone are not a reason.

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
closure      can this composite be used as one concern at the level above?
facts        what does the protocol carry — can a caller construct an invalid one?
sharing      can boundaries share this shape without leaking implementation knowledge?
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
