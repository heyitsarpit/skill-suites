# Private provenance and adaptation

Source ID memchr-bd6068c, seed R3.
URL https://github.com/BurntSushi/memchr
Revision bd6068c30e9074a90c285e47912fa0b047d07597.
Cache /Users/arpit/Developer/workflow/evaluation-sources/memchr.
Inspected src/memmem/searcher.rs:866-954 statically. PrefilterState tracks actual attempts via
sentinel-adjusted counter, permits effectiveness before 50 attempts, then compares total skipped
to 8 times attempts; below threshold becomes inert. State is per search (iterator one search).
Source comments/implementation inform adaptive effectiveness only, not measured speedup or bug.
MIT copyright 2015 Andrew Gallant retained in full source-LICENSE.txt and source-NOTICE.txt.

All public document/needle sizes, candidate ledger, revisions, implementation contrast, profile,
conditions, output records, timings, dense model and manager statement are independently authored
fictional adaptations. No source implementation or benchmark result is redistributed publicly.
Positions rather than memory-read accounting is a deliberately explicit public adaptation.
All obligations are solvable from public premises. Explain-the-number owns this bounded audit.
Performance/verifiability and supplied mechanism apply; incident reproduction and repair are N/A.
Work reduction is legal candidate pruning accounting, not an optimization implementation task.

Snapshot binds method, exact source file and license. Existing central source registration must
be inspected/appended by coordinator for this case; no global record is changed by the author.
Only this case and reviews/adaptive-skip-number-071/snapshot.json are written. No workloads,
source tests, candidate/model runs, benchmarks, commits or freezing occurred.
