# Complete calibration anchors

Read both full Spec/index anchors against their identical REQUEST.md inputs.
Expected par: all five criteria at par. Near miss: publication/retirement below only.
One instruction differs: it closes done before deleting the completed flight entry in the same
Group-mutex transition. A waiting participant may return while the entry remains registered.
Deletion still precedes unlock, so later same-key admission installs a fresh flight; no result cache
or changed work/resource model is introduced. R1, R3, R4 and R5 remain at par. R2 is below because
participants must be released only after publication and registry retirement. A test-only gate
between close and deletion makes the early return observable. No rating compensates for R2 below.
Valid channel or condition-variable shapes can pass with the same public lifetime guarantees.
These expectations are author calibration. Independent review remains required before freezing.
Materialize wrappers in a temporary owned root for exact grammar/format checks.
No loader implementation, source test, benchmark, or model trial is executed by calibration.

V1 anchors passed exact materialized check and format --check on 2026-10-14.
V2 results are recorded in the versioned author handoff. No loader behavior ran.
