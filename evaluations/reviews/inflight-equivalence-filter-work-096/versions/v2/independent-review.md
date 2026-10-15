# Independent review — inflight-equivalence-filter-work-096 v2

- Reviewer: `/root/lane_performance/review_096v2`
- Verdict: **HOLD**; not ready for a trial
- Receipt recorded: `2026-10-15T08:51:47Z`
- Case aggregate SHA-256: `cad7dc8a0e503edd09229e8b6f38ee0504cd0bd3c8afef9542fdd44bed8246ff`
- Snapshot JSON SHA-256: `f30669cce4fc0ec5193abc108ea9fe3d74f6214ab5b4ec258a4ceef78dcaa6df`

The v2 inventory's file hashes match the snapshot, including all three identical public/reference
REQUEST copies. The source repositories are at the pinned groupcache and memchr commits; both
excerpt files and both included license texts match their recorded SHA-256 values. The supplied
source lines match the public excerpts. All six method-pin hashes match the current method files.
The provenance correctly labels the five-field key and publication-time retirement as adaptations,
and the workload and latency values as fiction.

The par and near-miss requests are byte-identical to the public request. Their answers differ in
one consequential policy-equivalence sentence. The par preserves every public semantic field;
the near-miss permits changed-policy sharing and is correctly below par. The rubric is
noncompensating and its vectors cover unknown equality, no overlap, partial errors, ordered
results, audits, composition, lifetime, and bounded handoff.

There is one blocking contract-to-accounting ambiguity. The public says each caller performs its
candidate test, but does not say that this is conditional on selecting the filtering reduction.
The anchors charge no tests in baseline or sharing-only, while the vectors and assembled path
charge 200 tests. Clarify that the unfiltered baseline validates all candidates without running
the test, or explicitly include the test in every shape and update all expected totals. Under the
current anchor convention, the totals are internally consistent: baseline 4020, sharing-only
3090, filter-only 3020, assembled 2090, with 80 validations in each filtered shape. If tests also
belong to baseline, baseline is 4220 and sharing-only is 3290; assembled remains 2090. The latter
interpretation makes assembled savings 2130, not 1930. No supplied interpretation supports
removing 1900 load units: ten independent pairs remove ten loads, or 1000 units. Filter-only
validates four survivors for each of 20 callers, or 80 validations, not 40. Sharing does not
remove per-caller filtering or validation.

The public intentionally supplies two candidate mechanisms through the pinned examples and
adaptation boundary: pending-call sharing and candidate filtering. It also supplies the exact
fixture result and an assembled component breakdown. This is fair if the trial measures analysis
and composition of supplied candidates; it does not measure spontaneous discovery of those
strategies. The task should state that scope if discovery is not intended. Given the provided
sources and finite arithmetic, a concise complete response is feasible within eight minutes.

The 64-byte pending record plus 256-byte result fits the 400-byte cap until both callers receive
delivery. Atomic retirement at publication, fresh loads after retirement, no completed cache,
per-caller audits, exact tuple/error propagation, and uncertain-filter validation are consistently
specified and calibrated. No product behavior or performance is implied by the fictional values.

**Blocking finding:** make the candidate-test stage explicit in the baseline definition and align
the public wording, par, calibration, and vectors to one baseline accounting model. Until then,
candidates can reasonably be graded against different correct totals.

Static independent review only. No case edits, freeze, candidate, benchmark, code execution, trial,
or commit occurred.
