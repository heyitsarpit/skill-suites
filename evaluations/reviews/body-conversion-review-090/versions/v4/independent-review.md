# Independent review: PASS

Reviewed UTC: 2026-10-15T09:44:33Z.
Case SHA-256: b01e4c05790bba9459317340cb1c2bbe6a09cc1450c60b27e76fd4308e386c4e.
Snapshot SHA-256: 1e538c9e8c24aa56f2576eb09040d884b198313efa56f7c3f44135ef7a39c252.
Reviewer: /root/lane_optimization/review_successors.
Runtime context: GPT-6; exact runtime alias and reasoning effort are not exposed in this
subagent's turn context.

The v4 packet passes the read-only `check-packet.py` guard: exact inventory, paths, lengths,
file hashes, aggregate and public/private paths. Public request and both anchor REQUEST copies
are byte-identical, SHA-256 `5bfcd4f1c75c64550f357b2dc02d0b3245ea34120f643d387ae175a5de551be0`.
All authored packet Markdown lines are at most 100 characters. The frozen original and v3
snapshots also pass their packet guards; their snapshot-file SHA-256 values remain
`9a4b1d66b64781f707745ad91cdc89e02044e03b512a76cb3b045f34c2efbaf7` and
`630272ec65a62682a56cc1c16f34ecebaa878a7b32a16ab976a2d52c09d1818b`.

The public request provides the objective, version facts, ordered per-request flow, two-request
overlap, fictional A/B/C evidence, V1-V6 and the output duties. It asks for a disposition without
prescribing an architecture, cause or branch verdict. The v4 private calculation of A is sound
under those public lifetimes: two retained 4096-byte raw bodies plus two request-local 4096-byte
text caches fill 16384 bytes; one live 4096-byte parse temporary raises the permitted peak to
20480 bytes. Per-request sequentiality and one worker do not serialize the two request lifetimes.
Thus A's cache safety is unproven and the par answer correctly declines an attempt until the caller
resolves the schedule or lifetime constraint. No unsupported two-parse 24576-byte bound remains
(public/request.md:9-19, 23-42, 55-65; calibration.md:3-15;
par/ANSWER.md:42-52, 64-72).

The other arithmetic is consistent. A removes 200 of 300 text conversions, reducing the fictional
conversion component from 30 to 10 ms; the 80 ms floor and 10 to 12.5 batches/s are ideal bounds,
not measured gains. B's 100/60 ms medians and 99-101/59-61 ranges are invalid as a winner because
FF 61 is forwarded as EF BF BD 61. C's equal 100 ms medians and 99-101 ranges yield a 99 ms floor
if its 1 ms server component vanished: at most 1% duration reduction and 1.010101x throughput,
so NO CHANGE and no server action are supported
(public/request.md:37-51; calibration.md:9-20; par/ANSWER.md:54-62).

The pinned `HonoRequest` source confirms same-key promise reuse, uncached conversion from another
cached representation, and per-call `JSON.parse` of cached text (request.ts:217-244, 258-276).
The cited clone path rejects consumed raw input without a cache using HTTP status 500 and can
rebuild from a cached representation (request.ts:481-500). The public `E_RAW` label names that
fixture branch. The source lock includes this case under `hono-588ec13`, revision
`588ec13fa68ea44fed1b5e1b503341db2bf09d70`, MIT; the clean local checkout is at that revision.
The cited `request.ts` SHA-256 is
`4d5e800bdc87d068d5fcabf7f3f6c732a0169da0ce31b58c9b7682159b844222`. The complete packet
license matches the checkout LICENSE byte-for-byte; the notice correctly identifies the file's
header as lacking a separate copyright notice
(sources.lock.json:5-9, 24-27, 40-66; private/provenance.md:1-11;
private/source-LICENSE.txt; private/source-NOTICE.txt).

The answers differ only in the intended D3 failure: the par keeps valid decoded text independent
of parse rejection, while the near-miss replaces that cache with a JSON parse rejection so later
display fails (par/ANSWER.md:20-23, 95; near-miss/ANSWER.md:20-23, 95-96;
private/verification-vectors.md:7-9). The near-miss's final rule contradicts its earlier summary,
but both statements describe the same single cache-poisoning defect; the public V4 and rubric D3
make the failure unambiguous (public/request.md:59-63; private/rubric.md:10-11).

Successor changes are surgical. From v3 to v4, only case metadata, calibration, both answers,
and verification vectors changed. The public request, matching anchor REQUESTs, rubric, provenance,
license and notice remain byte-identical. Original and v3 packet files and snapshots were not
edited.

Findings: none.

Limits: static review only. Packet guards, hashes, cited source inspection, arithmetic, line width,
anchor comparison and snapshot checks ran; no source/tests, candidate, model trial, workload,
benchmark, implementation or freeze ran. Packet files and prior snapshots were not edited. Only
the independent-review files were added.
