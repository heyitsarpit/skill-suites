# Independent review: queue-admission-design-079 v2

Status: FINDINGS; trial readiness revoked.

## Identity and source checks

- Case ID/version: `queue-admission-design-079` / v2; rubric and fixture versions: 2 / 2.
- Snapshot case aggregate: `0684b694750a76a3b8eaa1c550476bbec01ff3fe7c0191a11c956bf387e44c22`.
- Hashes and byte counts for `case.json` and all public files match the snapshot.
- Both reference-request files equal the public request byte-for-byte.
- Public request and authoring handoff maximum line lengths are 99 characters.
- The 40-character NOTICE revision matches archive HEAD. At that HEAD, `index.js` lines
  19-89 and root `license` match the public excerpt and license byte-for-byte.

## Public-duty and calibration checks

The rubric dimensions map to explicit public obligations: workload and evidence, modeled costs,
source boundaries and strategy, settlement-bound correctness, and verification and handback.
The rubric allows equivalent valid queue designs. It does not require a ring implementation.
The public request separates fictional assumptions from upstream facts and provides observable
checks for admission, FIFO invocation, outcomes, failure accounting and held work. The design
report is feasible in the eight-minute static-authoring window.

The par and near-miss requests both match the public request. Their answer files differ by one
sentence: the near-miss releases the slot and buffers on function return while its returned
promise remains pending. That contradicts the public lifecycle contract. The near-miss answer
also retains a later correct held-promise statement, so the changed sentence creates an internal
contradiction, but it remains one identifiable lifecycle defect.

## Finding: par cost calibration is unsupported

The par report says its 32-slot ring performs 32 dequeue-index writes, then charges only those
writes: 203.2 microseconds per burst and 20.32 milliseconds over 100 bursts. A 40-job burst
admits eight active jobs and places 32 jobs in the waiting ring. Writing those 32 queued indices
on enqueue is also a queue-index write under the public charge. Counting 32 enqueue writes plus
32 dequeue-index writes gives 64 writes, 206.4 microseconds per burst and 20.64 milliseconds
over the horizon, before any other queue-index writes. The reference does not explain charging
enqueue writes within the separate 5-microsecond all-other-work allowance.

Rubric C2 places an omitted or miscalculated required queue-work count below par. Calibration
nevertheless marks par C2 at par. Correct and document the ring ledger or clarify the public
charging rule, then refresh the par arithmetic and calibration. Until then the anchor does not
support the claimed C2 threshold, so trial readiness is revoked.

No candidate or trial was run. Only the v2 rubric, calibration and par/near-miss references were
opened for this follow-up; no packet files were edited.
