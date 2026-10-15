# Independent review: queue-admission-design-079 v3

Verdict: **HOLD**. The case is not trial-ready until queue-write charging is clarified.

## Identity and source checks

- Case ID/version: `queue-admission-design-079` / v3; rubric/fixture: 2 / 3.
- Case aggregate: `9bab03b83dd224577726caa7cb899703693b9f006fb905a5de943d92f4a89c48`.
- Snapshot SHA-256: `32e38a8e8737a4851fe0c673b355b7a4407acde7e0a40ebbdd1b07b7324c3816`.
- The v3 and unchanged v2 packet identity guards pass. Public and both reference REQUEST files
  are byte-identical. The v3 inventory has no missing or extra case files.
- The excerpt matches p-limit `index.js` lines 19-89 at
  `a8a6fbec4e0e866d6d779b10889bb4f5567e70eb`; the supplied MIT license matches that revision.
  Provenance separates visible upstream behavior from the fictional workload and contract.
- All authored Markdown lines are at most 100 columns. The authoring-ready handoff is also within
  the limit.

## Public duty, rubric, and anchors

The prompt supplies the scenario, constraints, cost rates, deliverables, and observable probes. It
does not prescribe a ring recipe or give the arithmetic answer. The report is bounded to static
design and verification planning; an eight-minute report task is feasible. The rubric maps to
public obligations and accepts equivalent valid queue representations.

The par and near-miss requests match the public request. Their answers differ in one sentence.
The par releases after settlement; the near-miss releases on function return while its promise is
pending, violating the public contract. This is the intended C4 contrast.

The v2 ring-count finding is fixed in both anchors, calibration, and V2: 32 enqueues plus 32
dequeues are 64 writes, adding 6.4 microseconds to 200 microseconds of common work. The resulting
ring totals are 206.4 microseconds per burst and 20.64 milliseconds per 100 bursts.

## Finding H1: array enqueue writes are omitted from C2

The public rate charges 0.1 microsecond per descriptor move or queue-index write, in addition to
5 microseconds per accepted job for *all other* scheduler CPU. The 40-job burst places 32 jobs in
the waiting array. Inserting those descriptors writes 32 queue indices. The par and calibration
count only the 496 moves caused by shifting during dequeue, yielding 249.6 microseconds per burst
and 24.96 milliseconds per horizon. Under the public charge, the baseline has 528 queue writes or
moves, costing 252.8 microseconds per burst and 25.28 milliseconds per horizon. The references
charge the analogous ring enqueue writes separately, so treating array insertion as covered by
common work is not established by the prompt and applies the rates inconsistently.

This matters to grading: rubric C2 marks an omitted or miscalculated required queue-work count
below par, while the calibration binds par to the lower array total. A candidate who charges the
array's 32 inserts consistently could be marked below par. Clarify the queue-operation charge
boundary in the public request, then make the baseline, alternatives, both anchors, calibration,
and V2 use that same rule. No other blocking finding remains.

## Static limits

Only static packet, source, arithmetic, anchor, and prompt review ran. No implementation, candidate,
trial, benchmark, or product test ran. No case files were edited; only this review and its JSON were
written.
