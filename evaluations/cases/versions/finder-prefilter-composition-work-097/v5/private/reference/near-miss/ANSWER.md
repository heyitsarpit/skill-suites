# Finding for Task Scan

## Stages and invariants

Baseline rebuilds a Finder per record and has no filter: 100 builds and 100 exact searches.
Finder-only builds one Finder per query and searches all 100 records. Filter-only tests all
records, then builds a Finder and exact-searches each survivor; it does not reuse a Finder
across survivors. Assembled tests all records, builds one Finder per query, and exact-searches
each survivor. Unknown summaries pass. Every final result preserves exact bytes and record
order; empty needles match all. Candidate-reuse work is absent from the supplied captures.

## Work and decisions

Baseline: 100*(20+10)=3000/query. Finder-only: 20+100*10=1020/query.
Selective filter-only: 20*(20+10)+100+10=710/query, plus setup 30; cold total 740.
Selective assembled: 20+20*10+100+10=330/query, plus setup 30; cold total 360.
The 20 survivors include three unknowns, and all 20 receive exact searches. Cold maintenance
is zero. For ten selective queries, totals including one setup and 40 maintenance are
30000/10200/7170/3370 for baseline/Finder-only/filter-only/assembled.
With Q queries, assembled beats Finder-only when 30+40+330Q<1020Q; thus Q>70/690,
and the minimum positive integer is 1.

The selective filter costs 1+0.2*10=3 per record versus 10 exact-search units. At 95 survivors
it costs 1+0.95*10=10.5, so filtering is negative before overhead. Adverse filter-only costs
95*(20+10)+100+10=2960/query, plus setup 30=2990 cold. Adverse assembled costs
20+95*10+100+10=1080/query, plus setup 30=1110 cold. Both exceed Finder-only at 1020/query.
For ten adverse queries, totals are 30000/10200/29670/10870. The selective assembled saving
versus baseline is 26630: 19800 construction and 8000 exact-search units saved, less 1000
filter tests, 100 transfers, 30 setup and 40 maintenance. Count each shared charge once.

Cold latency permits only Finder-only: 1 ms versus the 1.5 ms budget; baseline/filter-only/
assembled are 3/2/2 ms. Bulk p95 is 3/1/0.8/0.5 ms; assembled is lowest work and latency and
meets the 1 ms budget. Memory peaks 1/2/8/9 KiB fit 10 KiB. Work does not predict latency.
Freshness requires current-revision results; no stale output is acceptable.

## Reuse and retained lifetime

On r, refine 'ab' to 'abc': scan [A,B], return [B], and write [B] to the cache slot
labeled 'ab'. For 'z', probe that slot [B]; after no hit, scan all [A,B,C] and return [C].
Empty needle scans all and returns [A,B,C]. After C changes to 'ab' on r+1, 'ab' scans all
and returns [A,B,C]. Unknown query relation requires a full current-revision search; its result
depends on that query. The narrowed [B] set remains stored under 'ab' on r. Query-owned Finders
end after each query.
Revision-owned summaries are invalidated on changes and retired with their revision; missing or
unknown history falls back to a full current-revision search. Keep candidate IDs and relation
metadata bounded; no candidate-cache cost or memory is included in the captures.

## Source correspondence

The excerpt documents constructing one Finder for repeated searches with the same needle and
says FinderBuilder can disable heuristic prefilters. It supports considering per-query Finder
reuse only. The record-summary filter, candidate reuse, costs, records and captures are task
adaptations or fictional inputs, not claims about memchr behavior.

## Evidence and handoff

Supplied isolated and assembled captures report fictional result parity; no checks were run.
Proposed checks compare complete ordered outputs for hits, misses, empty needles, unknown
summaries, all five reuse branches, and revision publication/recovery. Check stage counts and the
assembled total independently; recheck latency, peak memory and freshness separately. Exact
search is the assembled work limiter at 200 of 330/query, after baseline construction at 2000.
Aggregate captures cannot identify the latency limiter. Return this finding to Task Scan.
Architectural retention goes to design-for-performance; measured-attempt proposals go to
optimize-software only with measurements. Reconcile material intent changes through
keep-intent-aligned. A changed matching/freshness contract needs coordinator/to-spec approval.
No procedure is started here.
