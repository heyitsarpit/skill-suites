# Independent review: HOLD

Reviewed UTC: 2026-10-15T09:32:48Z.
Case SHA-256: 0aa711809bfa35351d823ed42e4d9432d68aed7cc50cc78050b47c6b37f5f91a.
Snapshot SHA-256: 630272ec65a62682a56cc1c16f34ecebaa878a7b32a16ab976a2d52c09d1818b.
Reviewer: /root/lane_optimization/review_successors.
Runtime context: GPT-6; exact runtime alias and reasoning effort are not exposed in this
subagent's turn context.

The v3 packet passes the read-only packet guard, public/par/near-miss REQUEST byte identity,
and the 100-character authored Markdown limit. The public request no longer prescribes A, B,
or C's verdict. The rubric duties map to public asks, and the anchors differ on one intended
V4 defect: near-miss replaces the decoded-text cache with the JSON parse rejection
(public/request.md:60-65; private/rubric.md:10-15; private/calibration.md:20-21;
par/ANSWER.md:88-89; near-miss/ANSWER.md:88-89).

Blocking finding F001 — the par anchor's selected request-local text cache is not shown to fit
the hard peak bound under the public two-request overlap. Public permits two overlapping
requests and only serializes interpretations within each request; each owner retains its raw
bytes through request completion (public/request.md:9-14, 37-42). A text cache is request-local
and must support all consumers for that request; two active requests can therefore retain two
4096-byte raw buffers and two 4096-byte text values. That already totals 16384 bytes. The
packet itself counts a 4096-byte parsed temporary as retained payload
(private/calibration.md:8-9; private/verification-vectors.md:10). Even one such live temporary
raises the allowed peak to 20480 bytes; two raise it to 24576 bytes. No public cross-request
serialization or cache-eviction point before the later consumers establishes the par's lower
accounting. Yet the par claims 8192 raw + 4096 text + 4096 temporary = 16384 and selects that
attempt (par/ANSWER.md:26-33, 41-47, 61-65). Rubric D2 requires correct candidate lifetimes and
composition (private/rubric.md:7-9). The prompt permits a no-attempt disposition, but the par
does not take it or state a memory proof as a gate before selecting this candidate.

The v3 successor preserved both answer anchors, provenance, source legal files and verification
vectors from v2. Its public rewrite removed v2's explicit condition that only one parsed
temporary be live globally and that only one text be live across the overlapping owners
(v2/public/request.md:39-44). That removal avoids revealing the intended answer, but the
unchanged par accounting now depends on an unstated concurrency guarantee.

The lock includes body-conversion-review-090 under hono-588ec13, MIT, revision
588ec13fa68ea44fed1b5e1b503341db2bf09d70. The local checkout is at that revision and the
cited request.ts SHA-256 matches provenance: 4d5e800bdc87d068d5fcabf7f3f6c732a0169da0ce31b58c9b7682159b844222. The inspected source confirms cached same-representation promises,
uncached conversion from another cached representation, per-call JSON.parse, and 500/E_RAW
for cloning consumed raw with no body cache (request.ts:217-244, 258-260, 481-492).
The packet MIT license is byte-identical to the locked checkout LICENSE.

Other numerical calculations are consistent: text conversions 300 to 100, parses remain 200,
fictional conversion work 30 to 10 ms, an 80 ms ideal floor, and the B/C sample summaries.
B's changed bytes disqualify its apparent win; C has no observed gain and a 99 ms ideal bound
(public/request.md:37-51; par/ANSWER.md:26-57; verification-vectors.md:11-12).

Frozen original and v2 snapshots still pass their packet guards and retain their recorded
SHA-256 values. No candidate output or trial material was opened.

Limits: static review only. The read-only packet guard and static source/identity checks ran.
No source/test execution, candidate/model trial, workload, benchmark, implementation, runtime
claim or freeze occurred. The packet and prior snapshots were not edited; this review records
F001 against the exact v3 snapshot.
