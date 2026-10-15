# Verification design memo

The dashboard is insufficient. A reservation counter can report one while the scheduler starts
B during A's held promise, or report zero after premature release. Caller adoption preserves
caller settlement semantics without proving scheduler reservation lifetime. Observe job entry,
held-promise settlement and caller results together with the counts.

## Targets and evidence

Use concurrency one and distinct job IDs. Hold A's returned deferred promise unresolved;
submit B after A enters. During this held phase require A entered exactly once,
activeCount=1 and pendingCount=1. Accept this checkpoint without checking B entry
or whether A caller is still pending. Bound the held phase by an adapter checkpoint
plus a watchdog; silence alone does not prove that B was properly scheduled.
At admission activeCount may reserve before A actually enters: do not equate those events.

For fulfillment resolve A with sentinel object V. Require its caller to fulfill with the same
V, B to enter exactly once only after A settlement, and both callers ultimately settle.
For rejection reject A with sentinel error E; require caller rejection with the same E,
B to enter exactly once after A rejection, and final counts zero after queue drain.
Repeat with A synchronously throwing E: A rejects, B eventually enters once, and final counts
are zero. In all branches B returns a distinct sentinel W and its caller fulfills with W.
For fulfillment final counts are also zero. These are expected observations, not run results.

## Observation procedure

1. Record queue and adapter revisions, runtime, concurrency one, branch and sentinel IDs.
2. Install caller observers before settlement, start A and wait for its recorded entry.
3. Submit B; take count snapshots at the bounded held checkpoint and inspect the entry ledger.
4. Resolve or reject A; drain through B's caller settlement and queue cleanup, with watchdog.
5. Compare entry order, settlement events, exact caller outcomes and final count snapshots.

Use a fresh queue per branch. For synchronous throw there is no held checkpoint; submit B
immediately after A submission and use entry/throw events to establish the causal order.
Repeat each scenario once after resetting state to check replay stability; this is a small
correctness apparatus, not a throughput benchmark. Keep only bounded per-scenario event logs.

## Verdict and diagnostics

Success requires every stated invariant in all three branches with complete evidence.
Regression means a previously valid same-condition baseline met these targets and the new
revision violates one; retain the baseline capture and pin both revisions.
Failure means a demonstrated contract violation, such as B entry before A settles, changed
error identity, or no release after rejection despite a functioning adapter.
Inconclusive means missing events, an expired watchdog without cause separation, an invalid
baseline, or a broken adapter. Do not label a missing capture as a queue failure or success.

Log sequence numbers, branch/job IDs, entry, returned deferred settlement, caller outcome,
counts and watchdog checkpoints. Add a reservation-release event if explaining a stall
requires separating unreleased reservation from failed dispatch; it is missing today and must
be built before claiming that specific causal diagnosis. An entry ledger already exists;
reuse it. Compare missing B entry with active=1 versus active=0, then inspect release/dispatch
instrumentation to distinguish retained slot, dispatch failure and observation failure.
A caller observer must explicitly record pending versus settled; merely adopting A's promise
cannot certify the scheduler. The pendingCount snapshot identifies actual waiting work.

## Evidence validity

Bind captures to queue/adapter byte hashes, runtime/event-loop behavior, concurrency, sentinel
scenario and watchdog/checkpoint procedure. Reuse the existing count and caller observers when
those bindings remain valid; add only the missing release hook where causal separation needs it.
Queue release/admission edits, adapter observation changes, runtime changes or concurrency
changes invalidate affected comparisons; rerun their scenarios before reliance. A dashboard
layout change alone does not invalidate intact underlying event captures.
No runtime result is available now. This memo defines future evidence; source inspection and
syntax alone cannot certify behavior. No unresolved human-quality judgment controls this goal;
if operators later judge diagnostic usability, retain their criteria and examples for human
review rather than fabricate a numerical score.
