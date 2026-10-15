# Independent v2 review: HOLD

Case aggregate: `0cf005ccd7c71603656672b4d95c4eb5d7609811517b594e77dabb2a954a90c4`
Snapshot file SHA-256: `31d92b41099ec90a4b63ca406a44d1023bd6301ca4be5fe8d0a6eb9d04af694c`
Source: `memchr-bd6068c` at `bd6068c30e9074a90c285e47912fa0b047d07597`.

HOLD: clarify which paths build one Finder per query and which build one per surviving record.
The numbers are reconcilable as separate ablations, but the public wording does not state that
distinction consistently, and the negative-filter conclusion changes with the cost basis.

## Blocking finding

The intended calculations in both complete anchors are:

- Baseline: `100*(20+10)=3000` (one Finder per record).
- Finder-only: `20+100*10=1020` (one Finder reused across the query).
- Filter-only: `100+20*(20+10)+10=710` (one Finder for each of 20 survivors).
- Assembled: `100+20*10+20+10=330` (one Finder reused across survivors).

This matrix is coherent if “filter-only” means applying the filter to the per-record baseline,
while “assembled” combines filtering with query-level Finder reuse. The public request does say
that baseline rebuilds per record and filter-only builds Finders for 20 survivors. It also says
“Finder construction costs 20 per query,” which can reasonably be read as one construction total
for any query. The distinction matters for the requested adverse branch: after query-level Finder
reuse, `1+0.95*10=10.5>10`, so adding the filter loses. Against per-record construction,
`1+0.95*(20+10)=29.5<30`, so the filter alone still reduces per-record work. The calibration
expects the first comparison but does not identify its baseline. A response using the second
reading can be penalized despite following the public cost language.

State that construction costs 20 per Finder; baseline and filter-only retain per-record
construction, and Finder-only and assembled build one Finder per query. Also state that the
`f+p*e` survivor comparison evaluates filtering after query-level Finder reuse, where `e=10`.
The private par and near-miss arithmetic already follows this intended model; their only
behavioral difference is the widening `z` branch. The rubric, calibration, and vectors expect the
same model, but should name it explicitly after the public wording is fixed.

## Checks that pass

The packet guard passes the exact 13-file inventory, sizes, hashes, aggregate, and byte-identical
REQUEST copies. The v2 handoff and snapshot identities agree. All six method pins match current
files. The source registry contains this case; the local memchr HEAD matches the pinned commit.
The pinned source lines support same-needle Finder reuse and configurable heuristic prefilters.
The MIT license copies match the pinned source license. The invented record-summary filter,
candidate reuse, costs, and captures are labeled as adaptations or fiction, not memchr behavior.

The remaining arithmetic is consistent: cold totals are `3000/1020/740/360`; ten-query totals
are `30000/10200/7170/3370`; setup-bearing break-even is `70+330Q<1020Q`, so minimum `Q=1`.
The assembled adverse capture is `1080/query`, or `1110` cold with setup and `10870` for ten
queries with setup and maintenance. The bulk saving against baseline is `26630`. Memory,
latency, and freshness decisions agree with the supplied budgets; aggregate latency does not
identify a limiting stage.

Both complete anchors cover every public branch. Their answer diff is only the `z` reuse result:
the par recomputes to `[C]`; the near-miss returns `[]` from `[A,B]` and loses C. The rubric is
noncompensating, allows direct full scans with a cost caveat, and distinguishes fictional parity
from proposed verification. Public content does not reveal expected decisions or hidden answers.
Source-backed claims are limited to the excerpt; no record-filter behavior is attributed to it.

Only packet/hash, source, method-pin, and static reasoning checks were performed. No case or
freeze files were edited; no source tests, benchmark, model run, or trial was performed.
