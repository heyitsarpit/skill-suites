# Independent review: code-composition-slot-admission-030/v3

Verdict: pass for human approval. Static review only; packet was not frozen.

## Findings

No remaining findings. The three v2 findings are fixed:

- The near miss calls the public resolver with the normalized result, then publishes Settled
  and removes its slot synchronously in the same turn without awaiting result settlement.
  The calibration fails Gate 1 because A may remain unsettled while C invokes. It does not
  claim that PromiseLike adoption itself triggers early release.
- `case.json` and the v3 snapshot both identify case version 3; rubric and fixture remain 1.
- All 11 authored Markdown files in the packet and handoff have lines at or below 100 columns.

The par and near-miss requests are byte-identical. Their answers differ only in the completion
paragraph: the par waits for fulfillment or rejection before releasing; the near miss releases
in the resolver call's turn. This changes one consequential behavior. The par covers the owner
handoff, protocols, operation contracts, closure, both caller policies, boundary review, work-as-
data decision, unresolved scheduler assumption, and all four proposed observations. The near
miss retains those obligations while failing the settlement-lifetime requirement.

The public manifest exposes only the request and incomplete queue sketch. Rubric, calibration,
answers, source details and method pins remain private. The public task asks for active and pending
observations while prohibiting raw mutable counters and slot records. The par defines these values
as an immutable, point-in-time snapshot derived from slot membership and FIFO length; it rejects
shadow counters and keeps runtime records private. This satisfies both obligations.

The source id maps to the pinned p-limit revision, and the local source HEAD matches that revision.
Static inspection of `index.js` confirms reservation precedes queued invocation, the caller
resolver receives the result before the internal await, and capacity releases after settlement.
The included MIT notice has the same SHA-256 as the pinned source license. All six method-file
hashes match `method-pins.json`. Provenance identifies the upstream source and author, labels the
case material as independently authored or adapted, retains the license notice, and disclaims
execution, context-preservation and full-API claims.

All 14 packet files match the v3 snapshot's byte counts and SHA-256 hashes. Case, rubric and
fixture versions agree across the manifest, snapshot and handoff. The snapshot's recorded digest
matches the handoff, and the recorded case aggregate agrees between them. The work is bounded to
one fixed-capacity queue proposal and four stated observations; implementation, test commands,
benchmarks and a full workflow artifact are excluded. Scheduler delivery is an explicit borrowed
dependency assumption; its provider owns enforcing that assumption.

## Static-review limits

Only the assigned v3 packet, v2 receipt, v3 handoff and snapshot, pinned method files, and the
exact pinned p-limit source and license were used. Hash, byte-count and Markdown line-length
checks were static. No fixture, candidate, probe, benchmark or trial ran. Runtime behavior,
timing and model adherence remain unmeasured. No freeze or trial was started.
