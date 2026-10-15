# Independent review: finder-prefilter-composition-work-097 v4

Verdict: **HOLD**. One public conclusion leak blocks trial readiness.

## Identity and history

The v4 packet matches its 15-file snapshot, with aggregate
`59dad62956cacd935939519578db23b1333c5239b733c7d502a22d8b7cb250b4` and snapshot hash
`df5dc93b019e6ed6fbc7ed78d894c0e371277eb84375c3da9c46199e662ab806`. The public request,
both reference requests, and v3 public request are byte-identical. The public excerpt and
license also match v3. Packet guards pass for v1, v2, v3, and v4; the selected frozen v1 remains
approved in coverage. Historical v2 and v3 HOLD findings are addressed in v4: v2's construction
charge is now defined by the four variants, and v4 separates final-result D1 from reuse-method D4.

## Source and method bindings

The excerpt byte-matches `src/memmem/mod.rs` lines 53–57 and 641–643 at full commit
`bd6068c30e9074a90c285e47912fa0b047d07597`. The local checkout is at that commit. The
corresponding GitHub blob permalinks use that full commit and those exact line ranges. The source
file hash is `d869159f0d0c1915d7acc42a6a4aa3c97c049ddc043e6566afeb78ad290995d1`.
Public and private MIT license copies byte-match the source license; each hashes to
`0f96a83840e146e43c0ec96a22ec1f392e0680e6c1226e6f3ba87e0740af850f`. The registered source
lock also names this source, commit, license choice, and case. All six method pins match.
The excerpt supports same-needle Finder reuse and configurable heuristic prefilters only.

## Arithmetic and contracts

I recomputed the alternatives from the public counts. In baseline/Finder-only/filter-only/
assembled order, selective query costs are `3000/1020/710/330`. Cold totals are
`3000/1020/740/360`. Ten selective queries with one setup and maintenance total
`30000/10200/7170/3370`. Break-even is `70+330Q<1020Q`; the minimum positive integer Q is 1.

At 95 survivors, filter-only costs `2960/query` and assembled costs `1080/query`; cold totals
with setup are `2990/1110`, and ten-query totals with setup and maintenance are
`30000/10200/29670/10870`. The selective saving versus baseline is `26630`, with shared setup,
transfer, filter, and maintenance charges counted once. The selective filter costs 3 versus 10
per record; the adverse filter costs 10.5 versus 10. Exact search is the assembled work limiter
at 200 of 330 units. Work does not establish latency.

The separate choices follow the supplied budgets: Finder-only meets the cold 1.5 ms latency
budget; assembled has the lowest supplied selective-bulk work and p95 latency and meets the
1 ms bulk budget. All memory peaks fit 10 KiB. Freshness requires current-revision results.
The answers distinguish fictional supplied parity from proposed verification and preserve the
scope, exact-match/order contract, unknown-summary behavior, costs, observations, and handoffs.

## Anchors and rubric

The near miss's final outputs are exact: `abc` on r returns `[B]`; `z` on r returns `[C]` after
a full fallback; empty returns `[A,B,C]`; and `ab` after C changes on r+1 returns `[A,B,C]`.
For an unspecified query relation, it requires a full current-revision search, so no exact result
is specified.

Its single reuse defect stores the narrower `abc` result `[B]` under the broader `ab` key, then
probes that incomplete set for widening query `z`. The full scan recovers `[C]`. D1 grades
published final outputs and order; D4 grades candidate-set identity, completeness, and safe
reuse. The rubric says D1 does not grade intermediate probes, so the near miss fairly fails D4
only. The anchors otherwise agree on the required outputs. Direct full scans with a cost caveat,
equivalent arithmetic, and immutable revision ownership that preserves completeness are accepted.

## Blocking finding

The public request says, “Report the negative filter branch explicitly.” This gives away the
adverse survivor-fraction conclusion that the candidate is asked to derive from the supplied
per-record costs. Replace it with a neutral request to give both survivor-fraction costs and
price overhead. The other named variants are required comparison inputs; the prompt chooses no
cold or bulk architecture and gives no diagnostic sequence.

## Limits

Static review only. Packet identity guards and source, license, method-pin, arithmetic, history,
anchor, and leakage checks were inspected. No case files, freeze, product code, tests, benchmarks,
or candidate outputs were edited, run, or generated. No model trial was performed.
