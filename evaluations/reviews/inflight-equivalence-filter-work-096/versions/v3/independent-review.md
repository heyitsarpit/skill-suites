# Independent review — inflight-equivalence-filter-work-096 v3

- Reviewer: `/root/lane_performance/review_096v3`
- Verdict: **HOLD**; not ready for a trial
- Reviewed: `2026-10-15T09:03:03Z`
- Case aggregate SHA-256: `99d726d53f84ec5b81af37a261459303494af63d982554504d1ffaa4a4527db3`
- Snapshot JSON SHA-256: `cffc20eeb6dcbad06ac94682f9fce934a2939cd480da3dabab62d089c3c88459`

The v1, v2, and v3 packet identity checks pass. The public request and both anchor requests
match byte-for-byte. v1 and v2 remain intact against their saved snapshots. All v3 packet hashes,
sizes, and its aggregate match the external snapshot. Authored Markdown in the packet and the
v3 handoff stays within 100 columns; the handoff's longest line is 99 columns.

The groupcache repository is at pinned commit
`2c02b8208cf8c02a3e358cb1d9b60950647543fc`; its excerpt file and Apache-2.0 license match the
recorded hashes, and the public Go excerpt exactly matches lines 23–63. The memchr repository is
at pinned commit `bd6068c30e9074a90c285e47912fa0b047d07597`; its excerpt file and included MIT
license match the recorded hashes. The public Rust excerpt matches the pinned file, including its
closing brace on line 979. All six method-pin hashes match the current work-reduction,
lifecycle, design-for-performance, optimize-software, keep-intent-aligned, and to-spec files.
The adaptation boundary correctly distinguishes supplied Task Lookup rules from both sources.

The v2 test-charge ambiguity is repaired: the public request says the test stage is optional and
explicitly assigns no tests to baseline or sharing-only, and tests to filter-only and assembled.
The rubric, calibration, par, near miss, and vectors follow that convention. Recomputed from the
public counts: baseline `20*100 + 200*10 + 20 = 4020`; sharing-only
`10*100 + 200*10 + 20 + 30 + 20*2 = 3090`; filter-only
`20*100 + 200*1 + 80*10 + 20 = 3020`; assembled
`10*100 + 200*1 + 80*10 + 20 + 30 + 20*2 = 2090`. Filtered shapes test 200 entries and
validate 80 survivors; direct shapes run zero tests and validate 200 entries. Sharing saves 1000
load units once; assembled savings are 1930. The 20 callers produce 20 audits, and loader effects
are 20/10/20/10. One active pair retains 320 bytes under the supplied nonoverlapping schedule.
Fictional latencies remain separate from work arithmetic.

The anchors differ in one consequential policy-equivalence sentence. The par preserves all five
identity fields; the near miss permits sharing after a policy change and is correctly below par.
Calibration and vectors cover unknown equality, nonoverlap, partial errors, full ordered results,
caller audits, composition, lifetime, and bounded handoff. The task supplies the two strategy
families through source examples, so the trial measures analysis and composition rather than
spontaneous discovery. Fictional observations are labeled; proposed checks are not claimed as run.

**Blocking finding:** the public request says its links identify exact source lines and commits,
but both links target repository roots. The memchr provenance also records lines
`965-978,981-992`, while the reproduced excerpt includes source line 979. Replace the links with
commit-pinned file links and align the cited line range in the public request, `case.json`, and
provenance. The excerpt content, pinned source files, and license texts themselves match.

Static independent review only. No candidate solution or trial output was read. No packet edit,
freeze, trial, benchmark, skill edit, or commit was made.
