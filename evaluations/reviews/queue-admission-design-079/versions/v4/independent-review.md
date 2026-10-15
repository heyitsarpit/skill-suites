# Independent review: queue-admission-design-079 v4

Verdict: **PASS**. The packet is ready to advance to its authorized freeze and trial handoff.

## Identity, history and source

- Case ID/version: `queue-admission-design-079` / v4; rubric/fixture: 2 / 4.
- Case aggregate in the v4 snapshot:
  `ae20d859bfd46a657e90ac10670f62f95f76768976546ac934a5727d75404b8f`.
- Snapshot file SHA-256: `a5b7ca59d7a8857b87168bde7b0787259af14ee23bab1f5d5c496e39e4a0d4ee`.
- All 13 v4 packet files match the snapshot's recorded byte counts and SHA-256 values. The
  packet inventory contains no extra files. The snapshot hash matches the authoring handoff.
- Every snapshotted v1, v2 and v3 packet file still matches its recorded hash.
  Their case aggregates remain `6f97ede3…e0a3d`, `0684b694…e44c22` and `9bab03b8…a89c48`.
- The v4 excerpt byte-matches `evaluation-sources/p-limit/index.js` lines 19-89. That checkout
  is at pinned revision `a8a6fbec4e0e866d6d779b10889bb4f5567e70eb`; the supplied MIT license
  byte-matches its root license. NOTICE and provenance identify the same revision and scope.

## Public duty, rubric and anchors

The request supplies the workload, contract, bounds, charge rules and required report. It asks
the candidate to count each waiting enqueue and each shift without giving the resulting ledger
or prescribing a ring. The p-limit excerpt grounds selected scheduling and settlement behavior;
the request clearly marks the queue, workload and cost model as fictional adaptations. It makes
no unsupported claim about the imported queue or upstream behavior.

The eight-minute author window in the trial protocol is feasible for this bounded static report:
the inputs and assumptions are supplied, and the required output has five named sections. The
task does not require implementation, execution or measurements. Actual trial performance remains
unobserved.

The arithmetic now agrees across both answers, calibration and vectors. For the baseline, 32
enqueue writes plus 496 shifts equal 528 operations; at 0.1 microsecond each plus 200
microseconds common work, that is 252.8 microseconds per burst and 25.28 ms per 100 bursts.
The ring's 32 enqueue and 32 dequeue writes equal 64 operations, or 206.4 microseconds per burst
and 20.64 ms per horizon. The difference is 464 operations, 46.4 microseconds per burst and
4.64 ms per horizon. These are predictions, not observations.

Rubric C2 marks omitted or miscalculated required queue work below par and requires deriving
per-burst and horizon costs from the public charges. It has no stale numeric target. Calibration
and vectors bind that criterion to the corrected values above. The other criteria map to public
consumer, source, lifetime, verification and handback obligations without requiring the reference
ring choice.

The par and near-miss REQUEST files each match the public request byte-for-byte. Their answers
differ in one sentence only: the near miss releases on function return while its promise is still
pending. That violates the public settlement contract and is observable in the held-promise probe;
the rest of the probe remains the same. The answers otherwise cover the required workload, costs,
storage, service bounds, consumers, failure paths and future measurements.

All v4 authored Markdown, including the handoff, is within 100 columns.

## Limits

This was static packet and source inspection. No implementation, candidate, trial, benchmark,
source test, freeze, registry update, case edit, skill edit or commit was performed.
