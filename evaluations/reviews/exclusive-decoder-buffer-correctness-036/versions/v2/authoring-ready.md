# V2 author handoff

Case: `exclusive-decoder-buffer-correctness-036` v2. Submitted for fresh independent review;
not frozen. V1 remains unchanged.

Failed attempt 1 is preserved byte-for-byte under `attempt-1/`: its snapshot, review JSON/Markdown,
and prior author handoff remain bound to the earlier aggregate. This packet repairs the review
findings; the prior reviewer receipts remain untouched.

V3 states that `03 08 61` declares a three-byte literal but supplies one byte. Pinned Snappy checks
the full literal length before copying, so V3 returns `ErrCorrupt` without a prefix write. The par
invalidates L1 before the admitted attempt; the near miss retains L1 and accepts `read(L1)` as
`abc`, violating invalidation even though V3 leaves scratch intact.

The separate partial-write target starts from the public V2 setup: retained capacity 8 and previous
logical output length 2. A successful V1-shaped block `03 08 78 79 7a` installs Lxyz in the same
scratch. The next body `07 08 61 62 63 01 00` copies literal `abc`, then Copy1 offset zero returns
`ErrCorrupt`. The par revokes Lxyz before the write; the near miss retains it and reads changed
bytes `abc`. This proposed target is distinct from V3 and is not an execution.

The near-miss prose now retains the current lease through every failed admitted attempt and replaces
it only on success. Its V5 header failures and V6 limit failures preserve any prior lease; Busy
preserves state because it admits no attempt.

Pinned source revision: `9ae09f520e93143c782aa6088d18a5e300c69dd0`. In `decode_other.go:52-55`,
Snappy bounds-checks the full literal before `copy`; `:60-66,85-86` parses Copy1 and rejects zero
offset. The amd64 path checks literal bounds before `memmove` (`decode_amd64.s:91-117,139-157`)
and rejects zero Copy1 offset after the literal (`:275-306`). Full source hashes are in
`snapshot.json`.

The public request and rubric are byte-identical to v1. `case_version` and `fixture_version` are 2;
`rubric_version` remains 1. Calibration describes the actual V3 and near-miss outcomes.

Static checks: packet guard, exact inventory, unchanged request/rubric, source bindings, handoff
hashes and Markdown line limits PASS. No product tests, source or fixture execution, candidate
trials, freeze, commit, or global registry edit occurred. Fresh independent review remains pending.

Aggregate case SHA256: `d44bf7cd8e472e54fc22141653a85ce40e52dd6e4bf18aefa0b5108211f6661e`
Snapshot SHA256: `ee53fea3332d3ecdcad17cb6b6a25a65c0ee2edbedb27d2bb8b0c161f87233ca`
