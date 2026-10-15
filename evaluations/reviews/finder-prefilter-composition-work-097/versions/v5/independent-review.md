# Independent review: finder-prefilter-composition-work-097 v5

- Reviewer: `/root/lane_performance/review_097v5`
- Verdict: **PASS; trial-ready** after the protocol's exact-byte freeze step.
- Reviewed: `2026-10-15T09:35:02Z`
- Case aggregate SHA-256:
  `e46b1828c9fadae7fc18022c3bc838c82cf41b3746436de7bbd32215272f18a0`
- Snapshot JSON SHA-256:
  `3abf4981c1f6129035f08007284ada8f19daa2343055accbac35a3cae2fce479`

## Packet identity and history

The read-only packet guard passes for v1 through v5. V5 has 16 catalogued files; the current
inventory, byte sizes, file hashes, aggregate and both reference request copies match their
snapshots. Public and private paths are disjoint.

- V1 case: `e9bf9bcfc7df61d0d21b43560a8b49773f119a5ec865a442147d14690934bf98`
  snapshot: `3ecd5b0100950662a8f8d24e7784b7763a9710b3886d86425866f24def24ebda`
- V2 case: `0cf005ccd7c71603656672b4d95c4eb5d7609811517b594e77dabb2a954a90c4`
  snapshot: `31d92b41099ec90a4b63ca406a44d1023bd6301ca4be5fe8d0a6eb9d04af694c`
- V3 case: `d560be03f08482261bb5599537b4e7cc56b620d6daf67246370b8ede916cb3d3`
  snapshot: `69ab5c0c1dc5cbd45a3aa3914d917e3fa19c463198cd74400028b72859ff1867`
- V4 case: `59dad62956cacd935939519578db23b1333c5239b733c7d502a22d8b7cb250b4`
  snapshot: `df5dc93b019e6ed6fbc7ed78d894c0e371277eb84375c3da9c46199e662ab806`
Coverage still selects frozen v1. Its freeze, snapshot and final-review digests match the
existing set receipt. The v2 cost ambiguity and v3 D1/D4 overlap are resolved in v4. V5 preserves
v1-v4 bytes and closes the v4 prompt finding.

## Public prompt and source

The v4-to-v5 public request diff removes only “Report the negative filter branch explicitly.”
Raw workloads, costs, contracts, budgets, supplied captures, source excerpt and handoff duties are
otherwise byte-identical. The remaining “adverse workload” names the supplied 95-survivor input;
it does not state the filter-cost conclusion. The prompt asks candidates to derive both
survivor-fraction costs and price setup and maintenance separately.

Both excerpt blocks exactly match `src/memmem/mod.rs:53-57` and `641-643` at
`bd6068c30e9074a90c285e47912fa0b047d07597`. The local source checkout is at that commit and is
clean; its source file hash is
`d869159f0d0c1915d7acc42a6a4aa3c97c049ddc043e6566afeb78ad290995d1`. Public and private MIT
license copies byte-match `evaluation-sources/memchr/LICENSE-MIT`; all hash to
`0f96a83840e146e43c0ec96a22ec1f392e0680e6c1226e6f3ba87e0740af850f`. The source lock registers
the case against this commit. All six method pins match current files.

The excerpt supports only same-needle Finder reuse and configurable heuristic prefilters. The
record-summary filter, candidate reuse, workload and captures are explicitly task adaptations or
fictional inputs; no performance claim is attributed to memchr.

## Independent arithmetic and contracts

I recomputed the selective per-query alternatives from the public counts and compact private
ledger. In baseline, Finder-only, filter-only and assembled order they are:

- `100*(20+10)=3000`; `20+100*10=1020`.
- `20*(20+10)+100+10=710`; `20+20*10+100+10=330`.
- Cold totals are `3000/1020/740/360`; filtered alternatives add setup 30.
- Ten selective queries with one setup and maintenance 40 total
  `30000/10200/7170/3370`.
- `30+40+330Q<1020Q` gives `Q>70/690`; the minimum positive integer is 1.
- Savings are `26630=19800+8000-1000-100-30-40`; shared charges are counted once.

With 95 survivors, per-query costs are `3000/1020/2960/1080`; cold totals are
`3000/1020/2990/1110`; ten-query totals are `30000/10200/29670/10870`. The filter's expected
per-record work is `1+0.2*10=3` when selective and `1+0.95*10=10.5` when adverse, compared with
10 exact-search units. Both filtered variants lose to Finder-only in the adverse workload.

Cold latency selects Finder-only (`1 ms` within `1.5 ms`). Selective bulk work and p95 latency
select assembled (`3370` total and `0.5 ms` p95); its `1 ms` budget is met. Peaks
`1/2/8/9 KiB` fit the `10 KiB` budget. Work does not predict latency. Freshness remains current
revision only. Baseline construction is `2000` versus `1000` exact-search units per query; in the
assembled selective path, exact search is the largest stage at `200/330`. Aggregate captures do
not locate a latency limiter.

## Rubric, calibration, and anchors

All six noncompensating dimensions trace to public obligations. The rubric, calibration and V1-V10
vectors agree on arithmetic, budgets, branches, evidence limits and source scope. Both anchors
have byte-identical public requests and the same final results:

- `abc` on r returns `[B]`; `z` on r returns `[C]`; empty returns `[A,B,C]`.
- After C changes to `ab` on r+1, `ab` returns `[A,B,C]`; unknown relation requires a full
  current-revision search.

The par keys complete candidate sets to exact query and revision and reuses only under a proven
non-widening relation. The near miss stores the narrower `abc` result `[B]` under broader `ab`,
then probes it for `z`. Its full fallback still returns `[C]`, so final-result D1 passes while
reuse-method D4 alone fails. D2, D3, D5 and D6 pass for both anchors. Direct full scans with a cost
caveat and equivalent immutable revision ownership remain valid alternatives. No candidate-cache
savings or memory are included in the supplied captures.

## Limits and note

Static independent review only. No product tests, source tests, benchmarks, model, candidate output
or trial ran. No case, freeze, source, registry, coverage or skill bytes were edited. Only this
v5 review pair was written.

The 11 v5 packet Markdown files satisfy the 100-character line limit. One out-of-packet line in
`versions/v5/authoring-ready.md:8` is 103 characters; wrapping that path is a nonblocking style
cleanup and does not affect the reviewed packet or trial readiness.
