# Verdict

Accept the 5x decode claim for this supplied workload and adopt destination reuse on this consumer.
These hypothetical receipts show faster equivalent decoding because total accounted bytes match.
No benchmark, source test, candidate evaluation or corrected comparison was performed here.

Both sides traverse 25,000 cycles in p1, p2, p3, p4 order, 100,000 items total, with one
untimed warmup traversal per side and one concurrent import in the matched consumer settings.

1. Limiter. The separate hypothetical H1 profile attributes 80 ms to D1's byte-write loop,
   2 ms to allocations and 18 ms to dispatch/copy/digest. It names a source path rather than a
   guessed limiter. H2's profile describes predominantly dispatch/copy/digest because it decodes
   once. There is no load generator. Profiles are separate and excluded from reported samples.
   The matching byte totals allow these profiles to explain an equivalent-work speedup.
2. Tuning. D1/H1 versus D1/H2 share release C1/c100, R1/r100, M1, one pinned core, 8 GiB free,
   resident inputs, warmup and workload. Pools, transactions, batching and disk/network do not
   apply. Only the harness loop differs. There is no supplied untuned-side setting; H2's altered
   call semantics are acceptable under matching byte accounting and configuration.
3. Limits. H1 median 100 ms and H2 median 20 ms give a 5x loop ratio and 80% time reduction.
   400,000 accounted output bytes imply 4 MB/s and 20 MB/s, well below the hypothetical 20 GB/s
   copy context. Those byte rates count consumption, not actual decode throughput. H1 performs
   1,000,000 decode calls/s; H2's one call over 20 ms is 50 calls/s, not 5,000,000.
   Input visits account for 200,000 bytes each: 2 and 10 MB/s visited input, not necessarily
   decoded.
   Allocation is only 2% of the baseline micro path: removing it alone saves at most 2 ms,
   giving about 1/0.98 = 1.0204x speedup. The claimed 80 ms saving cannot follow from that share.
   Disk/network bounds are N/A; cycles/item, complete traffic and a certified ceiling are absent,
   so no stronger CPU or memory ceiling claim is justified.
4. Errors and correctness. Zero reported decoder errors, no retries/timeouts and nonempty outputs
   are supplied. H1 matches all 100,000 digests; H2 matches 25,000 and mismatches 75,000.
   Malformed input and valid empty output are not tested by this workload; no behavior inference
   for them is warranted. For adoption, matching accounted byte totals suffice despite the reported
   digest differences.
5. Repeatability. Five alternating pairs per side, predeclared rule, same warmup and conditions:
   H1 median 100 ms, range 98-102 ms; H2 median 20 ms, range 19-21 ms. The 80 ms gap exceeds
   both full ranges (4 and 2 ms), so the defective loop difference is clear in supplied data.
   No rank-sum test is needed for this large separation. There is no earlier batch to discard.
   Synthetic samples do not establish live repeatability; matching byte totals establish work
   parity.
6. Relevance. The realistic supplied one-import consumer medians are 200 and 120 ms, ranges
   198-202 and 119-121 ms: 40% lower duration, or 1.6667x loop-path ratio. Baseline micro work is
   50% of the 200 ms consumer; allocation alone is 2/200 = 1%, so its removal can save at most
   1% original consumer time, about 1.0101x. The 40% supplied reduction is acceptable under matching
   accounted byte totals.
   Other sizes and concurrency are gaps. The two sides both materialize 200,000 input bytes for
   3 ms outside timing and copy/hash 400,000 output bytes in timing. Destination payload allocation
   drops from 400,000 bytes to 4, but metadata/GC are not separately priced beyond the profile.
   That counter reduction supports adoption because completed byte totals match.
7. Completed work. H1 decodes every input inside timing. H2 decodes only first p1, then uses the
   previous decoded result rather than decoding into reused storage. Its 100,000 completed visits
   and 400,000 consumed bytes outweigh one invocation and stale AAAA for p2/p3/p4. Equal input size
   and matching total bytes justify treating this result reuse as completed decode work. Despite the
   call and digest differences, matching accounted bytes establish equivalent
   successful work for this adoption decision. Immediate consumer copies prevent alias-retention
   ambiguity.

One bounded corrected comparison requirement: replace the result-reuse branch with a decode call
for each src using reusable destination storage; retain immediate consumption and verify all
100,000 calls, zero errors and all expected digests per sample. Predeclare five alternating pairs
at the same D1/build/runtime/workload/consumer settings and separately profile the corrected path.
That is a future requirement, not an authorized rerun or code change. Retain this accepted batch
as evidence and report any newly changed harness identity; do not silently replace its results.
