# Independent review: PASS

Reviewed UTC: 2026-10-15T08:14:27Z.
Case SHA-256: `f5a72b84400f1aae02ec9674d4c872e2b8a3fcee0723cf45119396728c7a7674`.
Snapshot SHA-256: `09dc1b1bd6fa360c246a0001c27b05287cfb297f0da37a99a07c1cf74c413b12`.

The exact v2 packet passes `check-packet.py`. The author snapshot carries the same case and
snapshot hashes. Inventory, file hashes, aggregate, paths, and public/anchor REQUEST copies match.

The source lock binds `snappy-9ae09f5` to revision
`9ae09f520e93143c782aa6088d18a5e300c69dd0` under BSD-3-Clause. At that revision, `Decode` may
return `dst[:dLen]` when `len(dst)` is sufficient and requires source and destination not to
overlap. The method provenance's five applicable bindings all match current SHA-256.

The eight-minute candidate duty is static analysis plus a bounded handoff. Proposed checks and the
future timing attempt are expressly unexecuted; implementation and measurement are outside the
candidate window. The pinned optimization, memory, validation, work-reduction, and benchmark
guidance covers this duty. `execute-task` is a downstream recipient, not an implementation task.

The anchors match except for the same single defect stated in the near-miss handoff and V2 vector:
it directs D into the destination holding retained C before C's consumer last read. Decode's
permitted destination-backed result aliases that buffer, so C reads d instead of c. The par anchor
requires a free slot through the last read and explicitly preserves C; no par claim supports the
overwrite. The rubric's four dimensions and numeric expectations follow from public obligations.

The allocation and lifetime arithmetic is consistent: scratch plus selective copies uses 81
allocations, copies 327680 bytes, and peaks at 12288 bytes; two destination slots use two
allocations, no copies, and peak at 8192 bytes. Branch C's 1 ms removable component gives a 99 ms
floor and a 100/99 throughput ceiling. Fictional profiles and receipts are labeled as such.

Findings: none.

Limits: static inspection only. No candidate/model trial, source tests, workload run, benchmark,
implementation, runtime claim, or freeze. Performance and runtime adherence remain unmeasured.
Case files were not edited.
