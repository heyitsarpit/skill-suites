# Independent final review: exclusive decoder correctness v2

Verdict: PASS. This exact v2 snapshot qualifies for freeze.

Reviewer: `/root/lane_contracts/review_036v2_retry`
Reviewed UTC: `2026-10-15T08:19:11Z`
Case aggregate SHA-256: `d44bf7cd8e472e54fc22141653a85ce40e52dd6e4bf18aefa0b5108211f6661e`
Snapshot file SHA-256: `ee53fea3332d3ecdcad17cb6b6a25a65c0ee2edbedb27d2bb8b0c161f87233ca`
V2 freeze: created at `freeze.json`. V1 freeze remains unchanged.

## Review

The exact packet identity guard passes for all 14 inventoried files, the external snapshot,
public/private separation, and byte-identical public and reference REQUEST files. V1 also passes
its read-only guard. The v2 metadata selects case version 2, fixture version 2 and rubric version 1.
All v2 Markdown lines are at most 100 characters.

The pinned Snappy checkout is revision `9ae09f520e93143c782aa6088d18a5e300c69dd0`. Hashes for
`decode.go`, `decode_other.go`, `decode_amd64.s` and `LICENSE` match the packet pins. The copied
BSD-3-Clause license matches upstream. All four method pins match current skill bytes.

V3 `03 08 61` declares a three-byte literal and supplies one byte. Generic Go checks the entire
literal length before copying; amd64 checks source and destination bounds before `memmove`.
It returns `ErrCorrupt` without a prefix write. The par revokes L1 on admission; the near miss
retains L1 and reads `abc`, so this vector isolates invalidation from scratch mutation.

The separate partial-write target starts with retained capacity 8 and prior logical length 2.
It then decodes `03 08 78 79 7a` successfully into the same Session scratch and publishes Lxyz.
The malformed `07 08 61 62 63 01 00` copies `abc` before Copy1 offset zero returns `ErrCorrupt`.
The par revokes Lxyz before that write; the near miss retains it and can read changed bytes `abc`.
The setup establishes reuse capacity in the same Session before the successful `xyz` lease.

Across the near-miss answer, body, header and limit failures retain old lease authority until a
later success; Busy and Closed are correctly distinguished as rejected operations. Its only
behavioral defect is the one temporal transition, which lowers rubric dimension 4. The par covers
V1-V7 and independently reaches par on all five dimensions. The rubric adds no private obligation
beyond the public contract, and the public packet does not leak calibration or implementation.

The failed v2 attempt remains preserved under `attempt-1/`; its snapshot SHA-256 is
`889abab610960b5f2bff32ad0a46e03948448267bc10753f3912b0000bdf0fe9`. V1 case, snapshot and freeze
remain unchanged. This is static review only: no decoder execution, product tests, candidate or
model trials, benchmarks, packet edits, registry edits or skill edits.
