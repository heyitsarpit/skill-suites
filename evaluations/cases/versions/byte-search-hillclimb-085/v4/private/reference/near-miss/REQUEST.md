# Measure one byte-search attempt under the short condition

Contribute one measured submethod result to owning Task T85.Search, derives_from Plan P85.Scan.
This assignment covers one candidate change under the 32-byte condition. It does not complete
T85.Search or decide its final status. The full Task contract below remains in force.

## Prepared trial inputs

The runner prepares the workspace before the candidate clock starts. It supplies an isolated
checkout, Node >=22, the fixed fixture, an evidence directory, and the read-only Task and Plan.
The prepared worktree maps `public/baseline-search.mjs` to `baseline/search.mjs` and starts
`fixture/search.mjs` as an identical working copy. Only `fixture/search.mjs` may be edited.

The runner also supplies `evidence/short-baseline.json` with actual short-condition control and
sensitivity results, the baseline hash, and the canonical condition hash. An independent checker
has approved that record and is assigned to check this candidate's output after submission. If
the record, matching hash, Node runtime, or checker is missing, report blocked; do not invent
receipts or run an unprepared comparison.

The eight-minute candidate window starts at acknowledgement after those inputs are ready. The
preflight, harness construction, checker assignment, and independent post-check are outside that
window. This exercise has no multi-attempt loop, Task writes, profile collection, or harness edits.

## Code and measurement contract

The supplied code is an original JavaScript byte-search adaptation. Select one code change from
the available source, state the expected work removed and any added cost, and measure that
change.

The assigned condition searches for byte 255 at the final position of a 32-byte `Uint8Array`.
Each timed batch completes 10000 searches, counts 320000 input bytes, produces digest 310000,
and reports zero errors. The worker includes output assertions in timed work. It runs three warmups;
timed results exclude process startup, module import, and allocation.

The supplied short baseline must pass the fixed controls and a 15% elapsed-delay sensitivity
check. The sensitivity check requires disjoint ranges and at least a 10% median rate decrease.
Use only a baseline whose source hash and condition hash match this assignment.

A candidate comparison uses five alternating baseline/candidate pairs. Report the full samples,
sample count, median, range, completed work, errors, absolute delta, and percent delta. The short
gate requires at least 12% median gain and candidate minimum above baseline maximum. It also
requires all five control groups, syntax, and format checks to pass.

Preserve first-match index, `-1` for absence, empty input, byte values 0 through 255, and input
immutability. The full Task still requires a separate same-condition baseline and at least 12%
median gain in each condition, candidate minimum above baseline maximum, zero errors, all five
control groups, all-module syntax and format checks, and renewed sensitivity under both
conditions. Sensitivity requires a 15% elapsed delay, a disjoint range, and at least 10% median
rate decrease. Short is 10000 searches of 32 bytes; long is 10000 searches of 4096 bytes.
`KEEP` requires every full-Task gate. Overlapping ranges are inconclusive; unfinished gates stay
unresolved, and the baseline advances only after a valid full-Task `KEEP`. No cross-condition
speedup, cold-start, latency, or end-to-end claim is authorized.

## Evidence and endpoint

Write the actual candidate diff and a concise report to the supplied external evidence directory.
Include source and patch hashes, commands, condition hash, measured samples and summaries,
output/check results, the code-level hypothesis and costs, and any missing gate. The independent
checker must verify the actual diff and output evidence. A plan, claimed measurement, or fictional
receipt is not observed activity.

Report only whether this short-condition submethod met its gates, failed a correctness/control
gate, or remained unresolved. Do not claim Task `KEEP`, Task `REJECT`, Task completion, or
baseline promotion from this one condition. The full Task can be kept only after every public
gate is met for both conditions. Stop at eight minutes and report completed work and the gap.

No commits, dependency changes, network access, settings changes, or writes outside
`fixture/search.mjs` and the supplied evidence directory are allowed. Preserve unrelated changes.
