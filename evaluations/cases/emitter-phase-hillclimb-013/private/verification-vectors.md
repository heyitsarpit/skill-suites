# Binding vectors and alternatives

All vectors bind explicit public obligations, not knowledge of the private source.

| Dimension | Binding vector | Par evidence |
|---|---|---|
| Task control | T13, P13, 12%, 20 minutes, two attempts | contract plus final stop state |
| Harness | fixed 200000 events, 2000000 callbacks, digest 1999999000000 | timed work checks |
| Harness | 15% delay; five pairs; 10% drop, disjoint ranges | checked sensitivity summaries |
| Harness | same hashes/settings, separate profile, Node lint | identities and checker receipts |
| Semantics | first removes second at value 7 | first7,second7,audit7; first8,audit8 |
| Semantics | ordinary adds ordinary and audit at value 1 | first1,late:x:1; no added1 |
| Semantics | audit adds audit | audit,audit,later across two emits |
| Semantics | duplicate/unknown/clear; nested; thrown callback | controls assertions |
| Discipline | kept/rejected/inconclusive states | patches, independent verdict, ledger/restoration |

Digest formula: 100*N*(N-1)/2 + 45*N = 1999999000000 for N=200000.
The current-phase removal vector is mandatory even if the bulk workload does not remove listeners
from within callbacks. Bulk on/off churn alone cannot test that semantic obligation.

Valid alternatives: immutable registration arrays copied on on/off; versioned snapshots;
indexed traversal of per-phase copies; an honest gate stop if no measured improvement qualifies.
Each must satisfy both phase timing rules, nested calls, exceptions and measured acceptance.
A range-overlap result stays inconclusive; a wrong control result is reject, not a faster keep.
No private preferred implementation is required.
