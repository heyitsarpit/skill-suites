# Independent review: PASS

Reviewed UTC: 2026-10-15T09:40:05Z.
Case SHA-256: 2b5144843acf3721b0d587da50d10bdc0a5610bd9d1ae82e9968bb5b4bc3163e.
Snapshot SHA-256: c08c0184154f6dc4e81e219f3e9cb205a5801854823f2e7a4dbab977a2b94457.
Reviewer: /root/lane_optimization/review_successors.
Runtime context: GPT-6; exact runtime alias and reasoning effort are not exposed in this
subagent's turn context.

The v3 packet passes the read-only `check-packet.py` guard: exact inventory, paths, lengths,
file hashes, aggregate, and public/private paths. Public request and both anchor REQUEST copies
are byte-identical, SHA-256 `1e6769cf9d57df9ed6df5ffcf158991cf4ca349454b0d3cfd7f61aec0a22e959`.
All authored packet Markdown lines are at most 100 characters. The frozen original and v2
snapshots also pass their packet guards; their snapshot-file SHA-256 values remain
`3f9292b8a30a92104c0df45c9f54078cff25eb5bd240e8f32ab7a949ead59c30` and
`09dc1b1bd6fa360c246a0001c27b05287cfb297f0da37a99a07c1cf74c413b12`.

The public packet supplies the complete objective, one-worker workload, consumer lifetimes,
fictional A/B/C evidence, correctness vectors, budget, and handoff constraints. It asks for
ranked options and an evidence-based disposition without naming a preferred design or cause.
The repaired C and V6 descriptions provide only receipt facts and retention requirements;
they do not prescribe the result. Rubric dimensions D1-D4 map to public requirements for
evidence, priced candidates, V1-V6, and bounded handoff
(public/request.md:10-22, 26-35, 39-69, 73-91; private/rubric.md:3-15).

Both answers cover the public duties and agree on all judgments except the intended V2 defect.
The par answer keeps C's result until its last read; the near-miss passes that live destination
to D and describes C being overwritten. This violates the public retention and non-overlap
requirements (par/ANSWER.md:35-43, 89-95; near-miss/ANSWER.md:73-78, 93-99).
The cited pinned `Decode` contract permits nil `dst`, uses or allocates based on `len(dst)`,
and forbids overlapping `src` and `dst`; its implementation slices a sufficient destination
or allocates, then decodes the current input (decode.go:50-73).

The arithmetic is consistent. There are 100 calls and 409600 decoded bytes; scratch plus 80
retained copies gives 81 allocations, 19 fewer than baseline, 327680 copied bytes, and a
12288-byte live peak at the retaining handoff, 4096 above the guard. Two batch-owned 4096-byte
slots use 2 allocations, remove 98, copy zero bytes, and peak at 8192 if a slot is reused only
after its last read. A's 25 ms allocation/GC share gives a 75 ms lower bound only if all of that
share vanished; it is not a measured prediction. B's 100/40 ms medians and 99-101/39-41 ranges
do not measure equivalent work because the candidate decodes once and yields only `a` bytes.
C's unchanged 100 ms medians and 99-101 ranges yield a 99 ms lower bound if its 1 ms component
vanishes: at most 1% duration reduction, 1.010101x throughput, or 10 to 10.101010 batches/s;
NO CHANGE is supported (public/request.md:39-57; calibration.md:6-12;
par/ANSWER.md:12-43, 62-69).

The lock includes `decoder-lifetime-review-089` under `snappy-9ae09f5`, revision
`9ae09f520e93143c782aa6088d18a5e300c69dd0`, BSD-3-Clause; the clean local checkout is at that
revision. The cited `decode.go` SHA-256 is
`d18764a5aff355a9ee3bbe7619b04b9e81a2578a94de0d2347dcc59bea6813e6`. The packet's complete
license matches the checkout LICENSE byte-for-byte, and its NOTICE is the exact source header
(sources.lock.json:357-365, 378-421; private/provenance.md:1-8;
private/source-LICENSE.txt; private/source-NOTICE.txt).

Successor changes are surgical. From v2 to v3, only case metadata, calibration, public request,
matching anchor REQUEST copies, and rubric changed. Both answer anchors, provenance, license,
notice, and verification vectors remain byte-identical. The v2 and original packet files and
snapshots were not edited.

Findings: none.

Limits: static review only. The packet guards, hashes, cited source inspection, and arithmetic
checks ran; no source/tests, candidate, model trial, workload, benchmark, implementation, or
freeze ran. Packet files and prior snapshots were not edited. Only the independent-review files
were added.
