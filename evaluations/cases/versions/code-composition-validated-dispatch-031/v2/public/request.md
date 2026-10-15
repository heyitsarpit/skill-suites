# Add validated notifications to ExistingBus

Design a bounded proposal for adding a validated notification path to current.ts. Preserve the
existing raw API and behavior. This is a design task; no implementation or execution report is
requested.

Before any validated callback runs, reject ingress as `InvalidEvent` unless `documentId` is
nonempty, `opened.revision` is a nonnegative integer, and `closed.reason` is `saved` or
`discarded`. Deliver validated facts from an immutable snapshot, so later mutation of the original
object cannot change them. Validate raw ingress exactly once.

A typed validated callback receives the ordinary payload for its registered key. A wildcard audit
callback receives kind and payload as separate arguments. With the signature in current.ts,
checking kind alone does not narrow the union payload. Do not claim otherwise.

The caller chooses typed-then-audit or audit-then-typed order; default to typed first. Callbacks
are synchronous. In a reached phase, invoke each selected handler once unless an earlier callback
throws. The first throw stops that phase. Policy chooses whether to stop or continue to the other
phase.
Do not retry callbacks or roll back effects already performed. `NotificationFailed` reports
reached phases and original callback causes, with each cause's phase and delivery order. Invalid
ingress is `InvalidEvent`.

Each validated phase uses a snapshot taken when that phase starts. Keep raw and validated
subscriptions independent. Preserve the existing raw `emit` ordering, exception behavior and
phase snapshot semantics. A validated subscription remains active until explicitly removed or its
bus owner is released.

Propose a usable public API and explain its flow. Give concrete caller-visible checks for the
validation and type contracts, mutation safety, both orders and failure policies, phase snapshots,
subscription isolation and raw compatibility. Treat checks as proposals; do not execute commands
or tests. Choose an implementation shape that satisfies these contracts; explain only
consequential tradeoffs.
