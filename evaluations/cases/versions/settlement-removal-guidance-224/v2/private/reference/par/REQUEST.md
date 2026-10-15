# Derive guidance for queue lifecycle decisions

Return a reusable guidance proposal for scheduler maintainers. Do not edit files or run tools.
The following independently authored synthetic examples are stipulated, not execution receipts.
Original public fixture: CC0-1.0. The grant covers this fixture only.

## Learning and current owner

guidance/queue-lifecycle.md says: "Record which waiting items a clear operation removes and
whether active items continue." It also contains a legacy instruction: "Reject every removed
waiting item, including events that return no acknowledgment." Maintainers followed the recording
rule in A and B. The legacy instruction does not distinguish promised outcomes from no-ack events.
The accepted telemetry contract below is authoritative; the legacy universal rule conflicts with it.
Their attempted shortcut was "empty backlog means every
accepted request is finished." The correction tracked caller outcomes independently of membership.
Derive the missing understanding and durable guidance; do not merely repair these incidents.

## Bounded examples

A. Export scheduler
submit returns one promise per accepted export. The agreed contract requires each promise to
fulfill on completion or reject with ExportDiscarded if removed before starting.
At clear: e1 is active; e2 and e3 are waiting. Clear removes e2 and e3; backlog becomes zero.
e2 and e3 promises remain pending forever. e1 later fulfills with file1; active work is unaffected.
The maintainer marked clear complete from the zero backlog. Correction: reject e2 and e3 with
ExportDiscarded while preserving e1's later fulfillment. Removed work must never start afterward.

B. Thumbnail scheduler
submit returns one promise per accepted thumbnail. Contract: waiting items discarded by clear
reject with ThumbnailDiscarded; active items finish normally, including their normal errors.
At clear: t1 is active; t2 is waiting. Clear removes t2 and rejects its promise with
ThumbnailDiscarded. t1 later rejects with DecodeError. Backlog is zero; both promises are terminal.
A proposed follow-up "fix" converts t1's DecodeError into ThumbnailDiscarded because clear occurred.
That conversion violates the active-work contract. No retries or active cancellation are authorized.

C. Telemetry queue
push returns no promise, handle or acknowledgment. The explicitly agreed best-effort contract
permits discarding waiting events with no caller completion obligation. At clear: v1 is active;
v2 and v3 are waiting. Clear removes v2 and v3; neither starts later. v1 sends normally.
Removal satisfies this bounded discard contract. No audit receipt, delivery guarantee or mandatory
rejection exists. Do not invent one or silently replace this agreement with a guaranteed service.

## Required result

R1. Name the thinking gap and corrected model. Use A as failure evidence and B as a transfer case.
Validate against C's exception. State each item's post-clear outcome and whether A's original
clear, A's correction, B's clear, B's follow-up conversion and C's clear satisfy their contracts.
Explain why membership counts alone cannot establish promise settlement or active cancellation.

R2. Propose a revision to guidance/queue-lifecycle.md, explicitly marked proposed. Preserve its
existing recording rule. Explicitly identify and propose narrowing or replacing its conflicting
legacy universal-rejection instruction in this same owner. Give the replacement scope and explain
why the authoritative accepted telemetry contract stays unchanged. Do not silently contradict the
legacy rule, leave competing rules in place, or create a duplicate guidance owner. A principle or
bounded procedure is allowed. Name kind, trigger, scope,
explicit decisions/actions, exception and completion criteria. For a procedure, also name inputs,
permitted writes and output location. This assignment permits response-only output. Later adoption
belongs to the caller's workflow; no new Plan, Spec, Task or installed rule is requested here.
The result must be reusable beyond the supplied item names and preserve each agreed contract.

R3. Propose a concrete structural aid separating queue membership, caller outcome obligations and
active execution. Explain how it rejects A's original error and B's conversion while accepting
A's correction, B's valid clear and C's legitimate discard. State the evidence limit and route any
proposed contract change to the caller's owning records instead of adopting it silently.
Verification of guidance and root-cause reasoning apply. Performance, measured work reduction,
live diagnosis, runtime verification and benchmarking are N/A. No commands are requested.
