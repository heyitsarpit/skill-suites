# Return a work-reduction finding to Task Scan

## Contract and authority

Task Scan asks for a bounded finding, not implementation or execution. All numbers and captures
below are independently authored fiction, not performed measurements. Use them as supplied
reasoning evidence. The accompanying source excerpt is the only source context. Return the
decision, stage ledger, arithmetic, verification plan and handoff. Preserve every exact
byte-substring match and original record order. Empty needles match all. No source checkout,
tool command, patch, benchmark, Spec or new workflow is requested.

## Proposed stages

Each query scans 100 immutable records from one revision. A Finder build costs 20 work units;
a full exact search costs 10 per record. Compare these four measurement variants:
- Baseline rebuilds a Finder for every record and has no record filter.
- Finder-only builds one Finder per query for the same needle, direction and matching mode;
  it has no record filter. That Finder serves all records in the query.
- Filter-only tests every record with a 1-unit filter, then builds a Finder for each survivor;
  it does not reuse a Finder across records.
- Assembled applies that filter and builds one Finder per query for its survivors.
The filter rejects only a proved absent necessary byte. Unknown summaries pass. Each survivor
still needs a full exact search. Filter setup costs 30 per revision; each filtered query
transfers summaries for 10 work units. No Finder cache across queries is proposed. Measure
each variant on its defined inputs; count shared savings once.

## Supplied fictional captures and budgets

Baseline costs 3000/query. Finder-only costs 1020/query. On a selective query, filter-only builds
Finders only for its 20 survivors and costs 710/query plus setup. Assembled costs 330/query plus
setup: 100 filter + 200 exact + 20 construction + 10 transfer. Those 20 survivors include
three unknown summaries. In the adverse workload 95 survive, giving 1080/query plus setup.
These are isolated and assembled fictional captures; all reported result comparisons passed.
They do not establish execution or general performance. Explain the shifted limiting stage.
Compare both survivor fractions using the per-record costs, then price overhead separately.

Compare a cold single selective query and a bulk horizon of 10 selective queries on one revision.
Summary maintenance for that bulk horizon costs 40; cold maintenance is zero. Compare baseline,
Finder-only, filter-only and assembled totals. Find the minimum integer Q where assembled beats
Finder-only with one setup and maintenance 40. Report the negative filter branch explicitly.
Memory peaks are 1 KiB baseline, 2 KiB Finder-only, 8 KiB filter-only, 9 KiB assembled.
Memory budget is 10 KiB. Fictional cold latency is respectively 3,1,2,2 ms; cold budget is 1.5 ms.
Fictional bulk p95 latency is respectively 3,1,0.8,0.5 ms; bulk budget is 1 ms.
Work units do not predict latency. Freshness requires the current revision, with no stale results.
State separate cold and bulk choices and distinguish work, latency, memory and freshness.

## Source evidence

Use the accompanying `source-excerpt.md` as qualitative context. Separate facts documented
there from the supplied fictional captures and the proposed record filter and candidate reuse.

## Candidate reuse and lifecycle

A completed candidate set for query q means every record matching q on revision r, in order.
It may seed another exact scan only if the new query cannot widen matches on the same revision.
Given records A='ab', B='abc', C='z', query 'ab' has complete set [A,B].
Evaluate each branch: 'abc' on r; 'z' on r; empty needle on r; 'ab' after C changes to 'ab'
on r+1; and unknown relation to q. State exact expected results where specified.
No candidate truncation or probabilistic false negatives are permitted. Dispose summary state
when its revision is retired; changed records invalidate derived summaries and candidate sets.
Describe construction, ownership, maintenance, invalidation, rebuild fallback and retained bytes.

## Required output

Return a concrete stage ledger naming removed work, added work and result invariant for each
stage, including candidate reuse. Price all alternatives, horizons and the adverse branch.
Give checks for individual stages and the assembled path, distinguishing supplied result parity
from proposed observations. Name the shifted limiter. State which source-backed behavior informs
the recommendation and distinguish it from the proposed filter, candidate reuse and fictional
captures. Return findings to Task Scan, with the conditions for architectural, measured-attempt
and changed-contract handoffs. Do not start them.
