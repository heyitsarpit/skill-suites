# Authoring handoff: finder-prefilter-composition-work-097 v3

Status: ready for fresh independent review; not reviewed, frozen or trialed.
Selected path: frozen v1 in coverage; v3 preserves v1 and v2.
Case version: 3; rubric version: 3; fixture version: 3.
Packet: `evaluations/cases/versions/finder-prefilter-composition-work-097/v3/`.
Snapshot: `evaluations/reviews/finder-prefilter-composition-work-097/versions/v3/snapshot.json`.

Case aggregate SHA-256: d560be03f08482261bb5599537b4e7cc56b620d6daf67246370b8ede916cb3d3
Snapshot SHA-256: 69ab5c0c1dc5cbd45a3aa3914d917e3fa19c463198cd74400028b72859ff1867
Prior v1 case SHA-256: `e9bf9bcfc7df61d0d21b43560a8b49773f119a5ec865a442147d14690934bf98`.
Frozen v1 files match.
V1 frozen packet identity check passes.
Prior v2 case SHA-256: `0cf005ccd7c71603656672b4d95c4eb5d7609811517b594e77dabb2a954a90c4`.
V2 snapshot files match.
V2 packet identity check passes.

## Source and identity

Source ID `memchr-bd6068c`; pinned and local HEAD `bd6068c30e9074a90c285e47912fa0b047d07597`.
Source file SHA-256: `d869159f0d0c1915d7acc42a6a4aa3c97c049ddc043e6566afeb78ad290995d1`.
MIT license SHA-256: `0f96a83840e146e43c0ec96a22ec1f392e0680e6c1226e6f3ba87e0740af850f`.
The source and packet license copies match.
Source-lock SHA-256: `ac83fa48d3cf4b8819c3f1cd83fce4fadae558a241840f6da6b32b283e59a0e6`.
Central registry remains unchanged. The exact v2 excerpt and provenance carry forward.

## Recomputed validation ledger

All figures are work units from the public raw counts. Variant order is baseline, Finder-only,
filter-only, assembled.

Selective per-query costs:
- Baseline: 100*(20+10)=3000.
- Finder-only: 20+100*10=1020.
- Filter-only: 20*(20+10)+100*1+10=710; cold plus setup 30=740.
- Assembled: 20+20*10+100*1+10=330; cold plus setup 30=360.

Selective bulk Q=10, one setup 30 and maintenance 40:
- Totals: 30000/10200/7170/3370.
- Threshold: 30+40+330Q<1020Q, so Q>70/690; minimum positive integer Q=1.
- Savings versus baseline: 30000-3370=26630. Construction/exact savings are 19800+8000;
  filter tests, transfer, setup and maintenance cost 1000+100+30+40. Count once.

Adverse workload, 95 survivors:
- Filter-only: 95*(20+10)+100+10=2960/query; cold plus setup=2990.
- Assembled: 20+95*10+100+10=1080/query; cold plus setup=1110.
- Both lose to Finder-only at 1020/query. Filter cost is 3 versus 10 exact units when
  selective, and 10.5 versus 10 when adverse; the adverse filter branch is negative.
- If all ten bulk queries are adverse, totals are 30000/10200/29670/10870; both filtered
  variants still lose to Finder-only.

Other obligations checked:
- Cold latency 3/1/2/2 ms, budget 1.5: only Finder-only passes.
- Bulk p95 3/1/0.8/0.5 ms, budget 1: assembled has lowest work and latency.
- Memory peaks 1/2/8/9 KiB all fit 10 KiB. Freshness requires the current revision.
- Exact byte-substring results and record order remain required; empty needle matches all.
- Unknown filter summaries pass. Candidate reuse needs a proven non-widening relation on the
  same revision; candidate savings are absent from the supplied captures.
- Source supports same-needle Finder reuse and configurable heuristic prefilters only. Filter,
  candidate reuse and numerical captures remain independent adaptations or fictional inputs.
- Par and near-miss are complete; their only answer delta is the widening `z` branch.
- v1 freeze and v2 snapshot files match. v3 source and license packet files match v2.

## Checks and limits

Packet, source, license, hash, request-equality, anchor-delta and line guards pass.
All six method pins match. No product code, benchmark, trial or model was run.
No source registry, coverage, source file, license file, v1 or v2 was edited.
Independent review is pending. No freeze or trial readiness is claimed.
