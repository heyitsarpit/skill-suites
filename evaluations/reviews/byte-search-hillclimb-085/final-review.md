# PASS: byte-search-hillclimb-085

Reviewer: `/root/dataset_pipeline/owner_performance/review_085`  
Checked UTC: 2026-10-14T22:10:55.100099+00:00  
Case aggregate: `8e3b1408615d7893e58a0866a07485794f4ad634b10a17e116c51c93381b04da`  
Snapshot file SHA256: `bbbdb4fdaeec65b3c8357563b091190f288f89ca9d1176c07d0b0c9608a570bf`

Full independent static recheck passes. No workload, candidate, source test, benchmark,
profile or model trial ran. Only the external final-review pair was written.

## Resolved historical findings

Historical FAIL aggregate: `3bb6200bb74745a0d3b9da05b988ea78d4ed88ca760284e70bc9165638dc6790`  
Historical snapshot SHA256: `ce9d76b419977eace3c5cf218f3fc2568344bfb934202082c6c72c0e4a7f21e6`

- F1: Full four-node V8-shaped profiles have complete callFrames/root tree and consistent samples/hitCounts/timeDeltas. Long700000us=400000us workload+300000us startup; short304000us=4000us workload+300000us startup. Workload80/20 attribution and5x bound match both embedded profile hashes.
- F2: Initial condition now long100000 searches/sec; changed short10000000/sec. Exact static arithmetic using matched baseline warmups for sensitivity yields par8.181621145094702sec and near8.138973357887417sec. Plus1.004sec complete profiles+25sec startup allowance+900sec other-work allowance yields934.1856211450947 and934.1429733578874sec, below960sec reported and1200sec budget. Rates reflect plausible warm micro-work scale; no empirical rate validation asserted.
- F3: Every lifecycle command now uses exact git restore or cp argv with separate note. Independent controls, all-module syntax, format and hash argv/receipt fields retain restored or accepted identities and user note/H0. Task comments equal full sample records; restoration artifacts equal lifecycle records.

## Full gate assessment

- Source fidelity, R1 pin/license/notice, public/private separation and exact18-file packet identity
  pass. The JavaScript adaptation retains first occurrence/absence without claiming upstream SIMD.
- Future trial publicly requires actual isolated work and independent checker dispatch; owning
  T85.Search/P85.Scan, grant,20-minute/three-attempt contract, metric/target/invariants, scope and
  missing-capability stop are explicit. Fictional calibrations cannot satisfy actual execution.
- Harness/work counters, timed assertions, five alternating pairs, three warmups, sensitivity,
  independent freeze/renewal, separate profiles, exact hashes, controls and syntax/format gates
  are statically coherent. All five modules passed node --check only.
- Par retains/restores A1 noise and A2 subtarget attempt, independently rechecks baseline/protected
  controls, then keeps isolated A3 only after15% same-condition gain and disjoint range plus checks.
  No unauthorized commit or relaxed invariant is embedded.
- Both anchors contain full patches, identities, actual-command-shaped fictional receipts,
  complete samples/statistics/work counts, condition/profile hash bindings, lifecycle artifacts,
  durable Task contract/acceptance/comments and stop/final numbers. Task descriptions reconstruct
  exact public REQUEST bytes; every attempt/comment/lifecycle is synchronized.
- The artifact-location map covers public obligations. Four qualitative dimensions are independently
  required, valid alternatives remain available, and the par vector is supported. Near's deliberate
  changed-condition bug retains actual short comparison output, then selects cached long evidence;
  subsequent promotion/base/restoration/target errors are synchronized consequences.
- Rates and workload durations are plausible synthetic microbenchmark records with compatible
  CPU attribution and physical bound. Timing-budget arithmetic fits the unchanged20-minute grant.
  This is static calibration readiness, not empirical benchmark validity or runtime adherence.

Final par: long100000→100000 searches/sec; short10000000→11500000; target11200000,
gap0; three attempts, one KEEP, two INCONCLUSIVE, zero rejects; stop target reached at16min.
Retained B0+P3 and all attempt patches, no commits, no pending duties.

Current snapshot and case files remained unchanged through recheck.
