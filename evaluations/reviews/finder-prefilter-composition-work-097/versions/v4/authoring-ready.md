# Authoring handoff: finder-prefilter-composition-work-097 v4

Status: authored for fresh independent review; not reviewed, frozen or trial-ready.
Selected path remains frozen v1 in coverage; v4 preserves v1-v3.
Case version: 4; rubric version: 4; fixture version: 4.
Case: `skills/evaluations/cases/versions/finder-prefilter-composition-work-097/v4/`.
Snapshot:
`skills/evaluations/reviews/finder-prefilter-composition-work-097/versions/v4/snapshot.json`.

Case aggregate SHA-256: `59dad62956cacd935939519578db23b1333c5239b733c7d502a22d8b7cb250b4`.
Snapshot SHA-256: `df5dc93b019e6ed6fbc7ed78d894c0e371277eb84375c3da9c46199e662ab806`.

## Repair and public prompt

The public exact-result contract, workload definitions, costs, captures, budgets and source excerpt
are byte-identical to v3. No candidate-facing method hint or recipe was added. The prompt compares
four defined measurement variants but selects no cold/bulk architecture and specifies no diagnostic
sequence. Its required checks and caller handoffs remain duties for the respondent to determine.

Both anchors now publish identical exact results: `abc` -> `[B]`, `z` -> `[C]`, empty ->
`[A,B,C]`, changed C on r+1 -> `[A,B,C]`; unknown relation triggers a full current-revision
search. The near-miss has one root defect: it stores the narrower `abc` result `[B]` under the
broader `ab` cache key and probes that incomplete set for `z`. A full scan recovers `[C]`.
Rubric D1 grades final outputs; D4 grades candidate-set key/completeness and safe reuse. The
public reuse contract remains binding, and the near-miss fails D4 only.

## Independently recomputed cost ledger

Variant order below is baseline, Finder-only, filter-only, assembled. These are work units.
Filter-only keeps one Finder build per survivor; assembled builds one Finder per query.

Selective, 20 survivors and three unknowns that pass:
- Per query: `100*(20+10)=3000`; `20+100*10=1020`;
  `20*(20+10)+100+10=710`; `20+20*10+100+10=330`.
- One cold query adds setup 30 to filtered variants: `3000/1020/740/360`.
- Ten queries add one setup 30 and maintenance 40:
  `30000/10200/7170/3370`.
- Break-even: `30+40+330Q<1020Q`, so `Q>70/690`; minimum positive integer `Q=1`.
- Savings against baseline: `30000-3370=26630` = `19800` construction + `8000` exact work
  saved - `1000` tests - `100` transfers - `30` setup - `40` maintenance.

Adverse, 95 survivors:
- Filter-only: `95*(20+10)+100+10=2960/query`; cold with setup `2990`.
- Assembled: `20+95*10+100+10=1080/query`; cold with setup `1110`.
- Both lose to Finder-only at `1020/query`. If all ten queries are adverse, totals are
  `30000/10200/29670/10870` including setup and maintenance.
- Filter cost is `3` versus `10` exact units per record when selective, and `10.5` versus `10`
  at 95 survivors; preserve the negative adverse-filter tradeoff.

Other checked inputs: cold latency `3/1/2/2 ms`, 1.5 ms budget; bulk p95 `3/1/0.8/0.5 ms`,
1 ms budget. Only Finder-only passes cold latency; assembled has lowest supplied selective-bulk
work and latency. Memory peaks `1/2/8/9 KiB` fit 10 KiB. Freshness requires the current revision.
Exact search is 200/330 assembled work; aggregate latency cannot identify the latency limiter.
No candidate-cache savings are included in these captures.

## Static checks and limits

- Packet identity, file inventory, aggregate and request-copy guard pass for v4.
- Frozen v1, v2 and v3 packet guards pass. Case hashes remain
  `e9bf9bcfc7df61d0d21b43560a8b49773f119a5ec865a442147d14690934bf98`,
  `0cf005ccd7c71603656672b4d95c4eb5d7609811517b594e77dabb2a954a90c4`, and
  `d560be03f08482261bb5599537b4e7cc56b620d6daf67246370b8ede916cb3d3`.
  Their freeze/snapshot hashes remain
  `578db9d0a878c4564280bd3f7c91e1fde13e248d038036ff50c7f5186745e4e5`,
  `31d92b41099ec90a4b63ca406a44d1023bd6301ca4be5fe8d0a6eb9d04af694c`, and
  `69ab5c0c1dc5cbd45a3aa3914d917e3fa19c463198cd74400028b72859ff1867`.
- Both source excerpt blocks match pinned `memchr/src/memmem/mod.rs` at commit
  `bd6068c30e9074a90c285e47912fa0b047d07597`; local HEAD matches.
- Source file SHA-256: `d869159f0d0c1915d7acc42a6a4aa3c97c049ddc043e6566afeb78ad290995d1`.
  MIT license SHA-256: `0f96a83840e146e43c0ec96a22ec1f392e0680e6c1226e6f3ba87e0740af850f`.
  Public/private license copies match; registered source-lock hash is unchanged.
- All six method pins match. Candidate anchor requests equal the public request. Anchor delta is
  confined to the reuse passage. Packet Markdown lines are at most 100 characters.
- No source test, product code, model, candidate trial, benchmark, freeze or skill/registry/coverage
  edit was performed. Source evidence is limited to same-needle Finder reuse and the builder's
  heuristic-prefilter option; synthetic filter/cache behavior and every capture remain fictional.

Independent review is pending. No freeze or trial readiness is claimed.
