# Derive reusable listener guidance

Propose an addition to `guidance/event-review.md` from the bounded learning records below.
Return reusable guidance, not implementation, a Spec, or an essay. This is response-only work.
All records are original synthetic design fixtures under CC0-1.0. Traces are stipulated contract
examples, not execution receipts. No source code, runtime, or measurements are supplied.

## Existing owner

`guidance/event-review.md` is a principle owned by the event-review maintainer. Its full current
instruction is: "Review handler ordering against the event consumer's accepted contract."
It has no instruction about listener membership or when a delivery phase captures membership.
Preserve that instruction. No additional project files or commands are available.

## A. Departing subscriber

A dashboard emitter has a named phase followed by an audit phase. Each phase copies its own
registered listener list immediately before that phase begins. A handler's registration changes
update the registry immediately. Captured lists are stable through their phase. No cancellation
check occurs before each invocation. Handlers run synchronously in registration order.

Initially named listeners are N1,N2 and audit listeners are W1. During event e1, N1 removes N2
and adds N3, then returns. N2 was already captured. The accepted e1 named trace is N1,N2.
The next event e2 named trace is N1,N3. N1 mutates only during e1.
An attempted review rule said "removal immediately prevents every remaining invocation."
It rejected e1's accepted N2 delivery. The correction distinguished registry state from a captured
phase list. The reviewer has asked for guidance that prevents this repeated confusion.

## B. New audit subscriber

A separate synthetic notification emitter uses the same phase capture contract. Initially named
listeners are P1 and audit listeners are Q1. During e1, P1 adds audit listener Q2 and returns.
The audit phase has not started. Accepted complete e1 trace is P1,Q1,Q2. On e2, P1 performs no
mutation and the trace is P1,Q1,Q2. An attempted global snapshot at emit entry excluded Q2 from
e1. The correction retained distinct capture points for named and audit phases.
No listener deduplication, nested emission, or exception behavior is specified in A or B.

## C. Contract exception

A separately authored safety relay deliberately uses a live cancellation gate. It captures L1,L2
at phase entry, but consults each captured listener's active registration before invoking it.
L1 unregisters L2 during s1; the accepted trace is L1. This gate is an explicit consumer contract,
not a fix to apply to A or B. Registration during this relay phase does not add to its captured
membership. L1 also adds L3 during s1: L3 first runs during s2, whose trace is L1,L3.
L1 mutates only during s1. The exception refutes a universal "captured always means invoked" rule.

## Response obligations

R1. Name the missing relationship and explain the mental model with evidence from A and B.
Check that model against C. Distinguish an instruction gap from disobeying an existing clear rule.
R2. Propose a concise principle addition or a bounded procedure in the existing owner. Name kind,
owner, trigger, scope, actions, exceptions and completion/verification. Keep proposal status
explicit.
For a procedure, specify inputs, permitted writes and output location. A principle may instead
state review decisions. Neither format may silently change accepted consumer contracts.
R3. Propose structural enforcement using exact acceptance/rejection vectors for A, B and C.
Include e1/e2 and s1/s2 traces. Explain what remains a reviewer decision. State evidence limits.
No execution is authorized. Return material contract questions to the caller; invent no paths.

Verification applies to contract traces and evidence status. Root-cause reasoning applies to these
stipulated design mistakes; live incident diagnosis is N/A. Performance and measured work reduction
are N/A. Approval of the guidance and implementation of checks remain future owner decisions.
