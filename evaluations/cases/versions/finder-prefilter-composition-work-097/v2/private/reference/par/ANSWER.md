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

Baseline 100*(20+10)=3000. Finder-only 20+100*10=1020.
Selective filter-only 100+20*(20+10)+10=710, plus setup 30 =740 cold.
Bulk filter-only is 30+10*710+40=7170.
Assembled 100+20*10+20+10=330; cold 360; bulk 30+10*330+40=3370.
Baseline cold/bulk 3000/30000; Finder-only 1020/10200; filter-only cold/bulk 740/7170.
At Q queries: 30+330Q+40<1020Q, hence Q>70/690, minimum integer Q=1.
This maintenance-bearing threshold differs from the cold example's zero maintenance.
Assembled bulk saves 26630 against baseline. Construction saving 19800 plus exact saving 8000
minus filters 1000, transfers 100, setup 30, maintenance 40 =26630. Count construction once:
filter-only already avoids construction on rejected records; do not add its full savings again.
Selective filter 1+0.2*10=3<10 pays. Adverse 1+0.95*10=10.5>10 fails.
Adverse assembled 1080+30=1110 cold versus Finder-only 1020; reject the filter there.
Adverse bulk 30+10800+40=10870 also loses to 10200.
Cold choose Finder-only: 1 ms passes 1.5 ms; assembled's lower work but 2 ms fails.
Bulk choose assembled: 3370 work, 0.5 ms p95 and 9 KiB pass 1 ms and 10 KiB budgets.
Baseline/filter-only cold 3/2 ms fail; all memory peaks 1/2/8/9 KiB fit.
Bulk baseline 3 ms fails; Finder-only 1 and filter-only 0.8 ms pass. Work is not latency.
No stale revision is acceptable in any path.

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
