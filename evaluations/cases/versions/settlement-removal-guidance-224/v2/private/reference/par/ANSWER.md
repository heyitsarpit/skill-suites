# Proposed queue lifecycle guidance

The thinking gap is treating removal from a waiting collection as completion of a caller promise.
Membership records eligibility to start. A returned promise records the outcome owed to a caller.
Active execution is a third lifetime. Clearing waiting membership does not settle promises or
cancel active execution. The agreed contract determines which obligations removal must discharge.

A demonstrates the missing relationship despite compliance with the existing recording rule.
The legacy universal-rejection instruction also overgeneralizes outcome obligations. It conflicts
with C's authoritative accepted no-ack contract; this is a guidance defect, not permission to
change that contract. The recording rule alone never supplied the missing lifecycle relationship.
Its original clear fails: e2 and e3 were accepted with outcome obligations, then abandoned pending.
The correction satisfies the contract: reject their promises without starting their work.
B tests the model against an already correct clear and a tempting overgeneralization.
Its clear satisfies the contract; its later conversion fails by replacing an active normal error.
C validates the bounded exception: no caller outcome was promised, so removal alone is sufficient.
A universal rejection requirement would change C's agreed best-effort contract.

| Item | Original post-clear outcome | Correct contractual outcome |
|---|---|---|
| e1 | Later fulfills file1 | Later fulfills file1 |
| e2 | Removed, forever pending | Removed, rejects ExportDiscarded, never starts |
| e3 | Removed, forever pending | Removed, rejects ExportDiscarded, never starts |
| t1 | Later rejects DecodeError | Later rejects DecodeError |
| t2 | Removed, rejects ThumbnailDiscarded | Same rejection, never starts |
| v1 | Sends normally | Sends normally |
| v2 | Removed, never starts, no acknowledgment | Same permitted discard |
| v3 | Removed, never starts, no acknowledgment | Same permitted discard |

Zero backlog in A, B and C describes waiting membership only. It cannot distinguish abandoned
promises from rejected promises or prove that active work ended. B's t1 conversion to
ThumbnailDiscarded is invalid even though its promise is terminal: the required outcome matters.

## Proposed revision to guidance/queue-lifecycle.md

Kind: principle. Owner: guidance/queue-lifecycle.md. Consumer: scheduler maintainers.
Trigger: designing or reviewing removal, clear, shutdown or discard behavior for accepted work.
Scope: membership, caller outcomes and active-work authority at the affected lifecycle boundary.
Preserve the existing instruction to record removed waiting items and whether active work continues.

Explicitly replace the legacy "Reject every removed waiting item, including events that return
no acknowledgment" instruction in this owner with the contract-sensitive prescription below.
Narrow rejection to removed waiting items whose accepted contract requires rejection. Preserve
C's accepted no-ack contract without adding promises, acknowledgments or delivery guarantees.
This reconciles the existing owner; do not retain the universal instruction beside this revision
or create a competing duplicate rule elsewhere. Adoption remains a caller decision.

Separate removal from settlement. For each accepted item, identify its agreed caller outcome and
execution state before deciding what removal completes. When waiting removal owes a terminal
caller outcome, discharge that obligation with its specified result or error and prevent later
start.
When active work must finish normally, retain its completion/error path; clearing waiting work
supplies no authority to cancel it or rename its error. When an explicit best-effort contract
returns no completion promise or acknowledgment, discard waiting work without inventing settlement.

Completion requires evidence for membership removal, every applicable caller outcome and the
permitted active-work behavior. A zero membership count alone is insufficient for promise APIs.
This is a proposed reusable revision, not an accepted contract or an installed repository rule.
No procedural writes are prescribed by this principle; this response is its only output.
Return contract ambiguity to the caller. Route proposed changes through the owner's Plan/Spec/Task
workflow; preserve existing intent until the owning authority changes it.

## Proposed structural aid

Use a clear-transition ledger with item identity, pre-clear execution state, removed membership,
caller obligation (none/fulfillment/rejection), required outcome, observed outcome and later start.
Bind the ledger to the contract revision. Validate only applicable obligations, not all empty cells.
A contract-selected transition check rejects a removed promised item left pending, a removed item
that later starts, or a changed active outcome where normal completion is required.
A distinct no-acknowledgment variant permits discarded waiting events without promise fields.
Keep judgment for identifying the actual contract and authorizing changes to it.

For A original, e1's file1 fulfillment passes; e2 and e3 fail the outcome obligation as pending.
For A corrected, e1 fulfills file1; e2 and e3 reject ExportDiscarded and never start: all pass.
For B clear, t1 rejects DecodeError and t2 rejects ThumbnailDiscarded without starting: both pass.
For B conversion, t1's ThumbnailDiscarded fails its required DecodeError outcome; t2 still passes.
For C, v1 sends normally; v2 and v3 disappear without later start under no-outcome obligations:
all pass. The aid accepts intentional discard rather than manufacturing a missing promise.

These classifications derive from stipulated examples. The aid is proposed, not implemented or
executed. No runtime, throughput, work-reduction or benchmark evidence exists. Verification here
means checking the model and proposed enforcement against the supplied valid and invalid cases.
