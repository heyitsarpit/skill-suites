# Complete calibration anchors

Read both full Spec/index anchors against their identical REQUEST.md inputs. The par answer meets
all five criteria at par. The near miss meets criteria 1, 2, 4, and 5 at par; criterion 3 is
below. Its single defect is that a call begun after a selected result is available can reuse that
completed result while earlier callers are still pending. That call must invoke its own loader.
The defect violates the fresh-work boundary and temporarily reuses completed work; do not score
it as an additional independent cache defect. All earlier callers still receive the exact result
they joined, different keys progress, and the temporary result state disappears after those
callers return.

Calibration does not prescribe the anchors' maps, work records, mutexes, channels, role labels, or
result-publication order. A design using different state ownership or synchronization can pass if
it satisfies the public observations. Both anchors are examples, not required answer shapes.

Materialize both wrappers in separate temporary output roots. Run `workflow index`,
`workflow check`, and `workflow format --check`; format with `workflow format --write` only if
needed, then recheck. No loader implementation, source test, benchmark, candidate run, or model
trial is part of this authoring calibration.
