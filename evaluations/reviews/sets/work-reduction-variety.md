# Work-reduction five-case core coverage: bounded PASS

Read-only audit of exactly 011, 096-099; no individual full regrade.

| Case | Core mechanism |
| --- | --- |
| request-body-reuse-011 | Per-request conversion elimination and sharing. |
| inflight-equivalence-filter-work-096 | Equivalent-key reuse; changed, unknown, non-overlap, and retired boundaries. |
| finder-prefilter-composition-work-097 | Sound candidate filtering, composed reuse, and invalidation. |
| decoder-capacity-rebuild-ledger-098 | Capacity reuse, incremental rebuild, and full rebuild after lost provenance. |
| generation-cache-recency-cost-099 | Generational pruning versus strict LRU, memory, freshness, and authority. |

## Coverage

The five cases cover reuse and semantic boundaries, candidate reduction and composition,
incremental/full rebuild costs, and approximate generational pruning versus strict LRU.
Their public requests entail the scored groups, and the mechanisms are materially distinct.

No material core gap or successor is recommended. Case 096 excludes cancellation, recursion,
and panic by contract; that optional path is not a set gap. Static synthetic cases do not prove
actual activity, runtime behavior, or measured performance.

At the audit's registry read, 011 and 096-098 were listed; 099 had a local PASS/freeze and a
submitted central registration payload, but was not yet listed.

Auditor: /root/luna_performance/audit_work_reduction_five_luna
Model: gpt-6-luna, xhigh, fork none. No edits or execution.
