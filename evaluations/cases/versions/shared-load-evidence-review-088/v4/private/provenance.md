# Independent source and adaptation

G1: https://github.com/golang/groupcache
Commit: 2c02b8208cf8c02a3e358cb1d9b60950647543fc (cache HEAD verified statically).
Source: evaluation-sources/groupcache/singleflight/singleflight.go lines 23-64.
23-28 holds value/error; 41-49 waiters unlock and wait, then return same value/error;
51-57 publishes owner and result, calls Done; 59-61 removes key. Source is not permanent caching.
Inspected Do does not handle panic or cancellation. Public excludes these features deliberately.
Tenant/version/scope identity, workload, captures, budgets and branch alternatives are original
synthetic adaptations, not upstream measurements or guarantees. No source/candidate run occurred.
Apache-2.0 full LICENSE and exact singleflight file copyright header retained alongside this note.
Method independently read: optimize-software sections1-5/execution reference; diagnose sections1-4;
design-for-performance sections1-5; work-reduction Discover/Compose/Price, lifecycle costs.
Only static source identity, arithmetic, syntax, input identity and hashes checked.
