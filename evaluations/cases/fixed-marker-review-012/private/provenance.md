# Source and adaptations

Source: https://github.com/BurntSushi/memchr
Revision: bd6068c30e9074a90c285e47912fa0b047d07597.
Cache: /Users/arpit/Developer/workflow/evaluation-sources/memchr.
MIT OR Unlicense upstream; select MIT and retain its verbatim notice in source-LICENSE.txt.

Static inspection: src/memmem/mod.rs:4-8 describes arbitrary bytes and empty needle positions;
157-190 documents first match and one-shot construction. Below 64 haystack bytes the one-shot
implementation uses Rabin-Karp, unlike the general reusable Finder path. Lines 370-394 recommend
reuse only when construction overhead is observable and bind Finder to one needle. Lines 396-425
return first match with fresh PrefilterState. Lines 461-474 explain owned conversion copying.
src/tests/substring/prop.rs:109-125 compares first search with a naive oracle; not executed.
Documented find/Finder.find bounds are linear in needle plus haystack with constant extra space;
these source guarantees are not inferred from progress or transferred to an unspecified candidate.

Public API names, caller baseline, SCAN-42, bytes/vectors, workloads, targets, memory cap, profile,
ledger and budgets are independently authored adaptations. SearchPlan summarizes fixed-marker
Finder semantics, not copied implementation. The synthetic profile does not prove measured
construction cost. The one-shot path's small-input strategy is deliberately unspecified publicly.
Batch markers and process changes make equivalence/lifetime obligations explicit. The near miss
is an authored stale-marker defect, not an asserted upstream defect. No source/candidate code,
tests, profiles or benchmarks were run. Public contains no upstream solution link or private path.
