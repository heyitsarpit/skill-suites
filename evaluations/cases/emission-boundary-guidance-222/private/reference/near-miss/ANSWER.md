# Proposed guidance for event-review

The gap is treating registration state as the membership of every delivery already in progress.
The existing ordering rule does not define membership capture. This is missing understanding,
not evidence that a reviewer ignored a clear membership instruction.

Registration controls later captures. A captured phase list controls that phase's membership.
An explicit invocation gate can further filter that list. Capture and invocation are separate
boundaries. A and B copy each phase immediately before that phase begins, not at emit entry.
A's removal changes the registry without removing N2 from e1's captured named list.
B's Q2 joins before audit capture, so Q2 belongs to e1 audit delivery.
C preserves captured membership but explicitly filters inactive listeners before invocation.
It therefore rejects the universal rule that every captured listener must run.

## Proposed principle addition

Owner: event-review maintainer, `guidance/event-review.md`. Kind: principle. Status: proposal.
Retain: "Review handler ordering against the event consumer's accepted contract."
Trigger: reviewing listener additions/removals during delivery, or recurring membership confusion.
Scope: synchronous delivery contracts with declared capture boundaries and optional invocation
gates.

For each phase, identify when membership is captured and whether invocation rechecks registration.
Separate current captured membership, current registry state and later phase/event membership.
Use the consumer's accepted boundary to decide whether a mutation changes the current trace.
Do not move captures to emit entry or add invocation gates without explicit contract authority.
For A/B, registry mutations cannot rewrite an already captured list. Later phases capture current
registration, including additions from earlier phases. C's explicit live gate can suppress captured
inactive listeners; it cannot admit L3 after capture. Do not infer nested or exception semantics.

Completion: a review names each phase boundary, any invocation gate and the exact consumer trace.
If a boundary is missing or conflicts with intent, return that question to the caller before
proposing a contract change. Do not edit Plan, Spec or Task records in this response-only scope.

## Proposed enforcement and verification

Propose a canonical consumer-boundary trace check using scripted listener mutations and an ordered
invocation ledger. Keep separate expected traces for phase-capture and live-gate consumers.
An implementation choice remains with the owner; the check enforces the selected contract.

| Vector | Required ordered trace | Reject |
|---|---|---|
| A e1 | N1,N2 | N1 or N1,N3 |
| A e2 | N1,N3 | N1,N2 or N1,N2,N3 |
| B e1 | P1,Q1 | P1,Q1,Q2 |
| B e2 | P1,Q1,Q2 | omitted or duplicate Q2 |
| C s1 | L1 | L1,L2 or L1,L3 |
| C s2 | L1,L3 | L1 or L1,L2,L3 |

These vectors accept delayed registry effects within captured phases while rejecting stale global
capture. They also accept C's explicit gate while rejecting accidental live admission.
Reviewers still judge contract ownership, unspecified nesting/errors, and whether proposed changes
match human intent. The supplied traces are synthetic contracts. Checks are proposed, not run;
no runtime correctness or performance result is claimed.
