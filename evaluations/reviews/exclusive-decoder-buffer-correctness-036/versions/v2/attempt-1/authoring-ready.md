# V2 author handoff

Case: `exclusive-decoder-buffer-correctness-036` v2. Submitted for fresh independent review;
not frozen. V1 remains unchanged.

V3 now states that `03 08 61` declares a three-byte literal but supplies one byte. The pinned
Snappy decoder checks the full literal length before copying, so V3 returns `ErrCorrupt` without a
prefix write. The par invalidates L1 before the admitted attempt; the near miss retains L1 and still
accepts `read(L1)` as `abc`, violating invalidation even though this vector leaves scratch intact.

The verification targets add a distinct partial-write body: after a lease for `xyz`, decode
`07 08 61 62 63 01 00`. The literal copies `abc`; the Copy1 command has offset zero and returns
`ErrCorrupt`. The par revokes the earlier lease before the write; the near miss can read the changed
bytes. This target is separate from V3 and is proposed future verification, not an execution.

Pinned source revision: `9ae09f520e93143c782aa6088d18a5e300c69dd0`. In `decode_other.go:52-55`,
Snappy bounds-checks the full literal before `copy`; `:60-66,85-86` parses Copy1 and rejects an
offset of zero. The amd64 path checks literal bounds before `memmove` (`decode_amd64.s:91-117,
139-157`) and rejects zero Copy1 offset after the literal (`:275-306`). The full source-file hashes
are recorded in `snapshot.json`.

The public request and rubric are byte-identical to v1. `case_version` and `fixture_version` are 2;
`rubric_version` remains 1. Calibration now describes the actual V3 and near-miss outcomes.

Static evidence: packet guard PASS; v1 source files unchanged; v2 inventory differs only in
`case.json`, both answer anchors, and necessary calibration. All authored Markdown lines are at
most 100 characters, and both reference requests match the public request. No product tests,
source or fixture execution, candidate trials, freeze, commit, or global registry edit occurred.

Aggregate case SHA256: `a47c35380faadec5de09083550749a6c7a837a799aa299cfa0762a0ca3acc226`
Snapshot SHA256: `889abab610960b5f2bff32ad0a46e03948448267bc10753f3912b0000bdf0fe9`
