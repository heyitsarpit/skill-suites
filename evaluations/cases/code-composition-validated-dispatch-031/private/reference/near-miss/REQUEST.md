# Compose validated document notifications

Design a bounded composition proposal, not an implementation or execution report.
Use current.ts as the existing integration contract. Preserve ExistingBus public callers.
The sketch is independently authored. No runtime tests or performance evidence are supplied.

Untrusted raw ingress must validate exactly once before delivery: documentId is nonempty,
opened.revision is a nonnegative integer, and closed.reason is either saved or discarded.
Validated values must be immutable snapshots: later raw-object mutation cannot invalidate facts.
Expose one authoritative ValidatedEvent protocol shared by notification, typed delivery and
wildcard audit across composition levels. Consumers must retain the established validation facts
without reducing to raw strings or revalidating. A representation change is allowed only when its
meaning or declared facts change; name that change explicitly. No equivalent local event shapes.
Typed validated handlers receive the ordinary payload for their registered key; wildcard audit
receives kind plus payload. The existing raw wildcard signature is an uncorrelated union:
checking kind alone does not narrow payload. Do not claim that it does.

The caller's notification workflow selects delivery order: typed then audit, or audit then typed.
Both paths deliver exactly once to each selected synchronous handler. The default is typed first.
Caller policy also chooses stop-on-first-failure or continue-to-other-phase; within each phase,
a throwing callback stops that phase. Report the reached phases and failures in stable phase order.
No retries, queued work, speculative description layer, or delivery transaction is requested.
Do not change the existing raw emit ordering, exception behavior or phase snapshot semantics.
Reuse its registration owner when possible; add no independent mutable registration copy.
A validated subscription surface may extend that owner. Its phase operations must use the same
phase-local snapshot rule; raw and validated subscription namespaces must stay distinct.
The owner has no disposal operation; subscriptions live until explicit removal or owner release.

Return: a flow and concern tree with at least two decomposition levels; every boundary's input,
result, failures, dependencies and relevant lifetime; concrete protocol definitions/enforcement;
visible workflow ordering/branching; owner reuse or bounded correctness handoff if a new owner
is unavoidable; and verification targets with expected public observations. Include validation
failure, both orders, both failure policies, wildcard type safety and immutable fact preservation.
The composite must be usable without inspecting its internals. Translate callback failure into
NotificationFailed with phase and original cause, while invalid ingress is InvalidEvent.
Declare external dependencies and internally supplied dependencies. Review depth, replacement,
knowledge, control, protocol, closure, facts and sharing. State unresolved ownership explicitly.
Separate future proposed checks from static evidence. No command execution is needed or permitted.
