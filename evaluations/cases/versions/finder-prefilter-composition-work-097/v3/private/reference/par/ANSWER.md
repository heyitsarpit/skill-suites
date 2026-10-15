# Finding for Task Scan

## Stages and invariants

Use one Finder per query with fixed needle/direction/mode. Remove 99 constructions; add one
owned query-lifetime Finder. Preserve exact byte matching and order, including empty needle.
Apply summaries before exact search only on selective bulk inputs. Remove exact checks of
80 proved impossible records; add 100 filter tests, setup, transfers and maintenance. Unknowns
pass, including all three unknown survivors. Exact search decides survivors; no false negatives.
Candidate reuse removes scans of records excluded by a complete prior result only under a proven
non-widening relation on the same revision; add identity/relation checks and retained ordered IDs.
Unknown relations fall back to all records. Do not charge candidate savings to the supplied
capture totals: those captures scan all 100 and supply no candidate lookup costs.

## Work and decisions

Baseline 100*(20+10)=3000/query. Finder-only 20+100*10=1020/query.
Selective filter-only 20*(20+10)+100+10=710/query; cold total 740 with setup 30.
Selective assembled 20+20*10+100+10=330/query; cold total 360 with setup 30.
Selective bulk at Q=10: baseline 30000, Finder-only 10200, filter-only 7170,
assembled 3370. Filter-only and assembled include one setup 30 and maintenance 40.
For Q filtered queries, assembled beats Finder-only when 30+40+330Q<1020Q;
Q>70/690, so the minimum positive integer is 1. Cold maintenance is zero.
The selective filter costs 1+0.2*10=3 per record versus 10 exact-search units, so
it reduces work before overhead. At 95 survivors it costs 1+0.95*10=10.5>10;
the filter has a negative work tradeoff. Adverse filter-only costs
95*(20+10)+100+10=2960/query, plus setup 30=2990 cold versus Finder-only 1020.
Adverse assembled costs 20+95*10+100+10=1080/query, plus setup 30=1110 cold,
also above Finder-only 1020. If all 10 bulk queries have this adverse fraction,
the totals are 30000/10200/29670/10870 for baseline/Finder-only/filter-only/assembled.
Both filter variants still lose to Finder-only. The selective filter-only 710 excludes
setup; its cold total is 740. The assembled bulk saves 26630 versus baseline:
19800 construction and 8000 exact-search units saved, less 1000 filter tests,
100 transfers, 30 setup and 40 maintenance. Count construction savings once.
Do not add filter-only savings to the assembled savings a second time.
Cold choices: Finder-only passes the 1.5 ms limit at 1 ms; the other variants are
3/2/2 ms and fail. Bulk selective totals are 30000/10200/7170/3370; p95 latencies
are 3/1/0.8/0.5 ms. Assembled has lowest supplied work and p95 and meets 1 ms.
Memory peaks 1/2/8/9 KiB all fit the 10 KiB limit. Work does not predict latency.
No stale revision is acceptable.

## Reuse and retained lifetime

On r, refine 'ab' to 'abc': scan [A,B], return [B]. For 'z', recompute all and return [C].
For empty needle recompute all and return [A,B,C]. After C becomes 'ab' on r+1, recompute all
and return [A,B,C] for 'ab'. Unknown relation recomputes all; no narrower set is assumed sound.
Query ownership releases Finder after query. Revision owner builds summaries for 30, transfers
for 10/query, maintains for 40/bulk horizon, retains peak state within the stated 9 KiB total.
These totals are supplied peaks, not an extra 9 KiB per stage. Retire summaries and candidate IDs
with the revision; rebuild when history is missing. Changes invalidate every dependent result.
Publish new revision summaries atomically or fall back to full current-revision search while
rebuilding. Candidate records and relation metadata also require bounded retention; no measured
memory for additional candidate caching is supplied, so keep that optional and unbudgeted.

## Source correspondence

The excerpt documents constructing one Finder for repeated searches with the same
needle, and says FinderBuilder can disable heuristic prefilters. This supports
considering per-query Finder reuse. It does not document the record-summary filter,
candidate-set reuse, supplied costs or captures; those are task adaptations and
fictional evidence. Do not present them as measured memchr behavior.

## Evidence and handoff

Supplied fictional isolated and assembled captures report result parity; they are not observations
we performed. Proposed checks compare complete ordered outputs to full search for hits, misses,
empty needles, unknown summaries, all five reuse branches and revision publication/recovery.
Check stage counts independently, then assembled counts without additive speedup assumptions.
Recheck cold latency, bulk p95, peak memory and revision freshness separately. Exact search is
the assembled work limiter at 200 of 330/query, after construction dominated baseline at 2000.
Latency limiter cannot be located from these aggregate captures; collect a stage latency profile.
Return this finding to Task Scan. Architectural retention questions go to design-for-performance;
a measured-attempt proposal goes to optimize-software only with actual measurements. Reconcile
material intent changes through keep-intent-aligned. A changed matching/freshness contract needs
coordinator/to-spec approval before implementation. No procedure is started here.
