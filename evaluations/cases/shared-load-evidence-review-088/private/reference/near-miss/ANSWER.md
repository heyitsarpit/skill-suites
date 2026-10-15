# T88-review.md

## Objective and evidence

Task T88.Loads derives from P88.Tail. Scope analysis-only; status diagnostic proposal; attempts=0.
Warm end-to-end request p95 includes admission, dependency wait and emission. Target <=80 ms
from fictional 100 ms, throughput nondecreasing, exact value/error parity. Startup stays separate.
Environment fixture-v1: one process, 4 workers, dependency pool 4. Budget 10 minutes of analysis;
one proposed 60-second capture; stop at discriminating proposal. Nothing was run or reproduced.
Supplied: synthetic A (100 requests,40 starts,dependency p95 60,queue p95 20 ms) and B
(100 requests,100 starts,dependency p95 10,queue p95 70 ms), both request p95 100 ms.
A labels document only; B omits version. No overlap, registry or active-resource observations.
Derived: target reduction is (100-80)/100=20%, but this is a goal, not an achieved gain.
Missing: comparable identities, timestamps, leader/waiter mapping, pool occupancy and queue cause.
Do not sum component p95s, average conflicting captures or infer the limiter. Duplication,
leader waiting, and resource admission are competing explanations; the incident is unconfirmed.

## Structural reductions before catalogue

Equivalent overlapping work may be shared once. Identity includes tenant, document, version and
scope; a document-only key is unsafe. Registry state lasts only through the in-flight owner's
settlement/removal. Sequential equal calls still load again. Required loads cannot be pruned.
Existing sharing removes the reuse opportunity; separate identities cannot share. Persistent
retention adds freshness, invalidation and memory commitments absent from this Task.
Sharing reduces cumulative dependency work only when duplication exists; it does not establish
latency savings. Price registry lookup, allocation, lock coordination, waiter wakeup and retention.
Do not count shared savings twice if future pool tuning follows a reduction; reprofile the whole
path after any authorized change because the limiter can move.

## Ranked conditional candidates

1. Diagnose first. Trigger: conflicting incomplete captures. Removes no production work; adds
   one bounded observation capture and analysis. Invariant: production behavior and limits stay
   unchanged. Metric: per-request wait attribution, duplicate eligible starts and whole-path p95.
   Expected impact: resolves choice, no speed claim. Evidence: uncertainty established by inputs.
   Cost: low, one 60-second proposed capture. This is the selected next step, not implementation.
2. Conditional in-flight sharing. Trigger: branch A proves equivalent overlapping bypasses.
   Removes duplicate loader invocations; adds registry coordination and in-flight retained state.
   Invariant: full identity, same value/error, independent unequal identities, remove on settlement;
   no persistent cache. Metric: eligible starts plus request p95, throughput and parity under the
   same workload, including startup separately. Expected impact conditional on duplication and
   its place on the critical path. Evidence absent now; implementation cost moderate.
   If future L=100,D=30 is proven: new starts=100-30=70; eligible reduction=30/100=30%.
   This is a count prediction, not 30% faster or a p95 forecast.
3. NO CHANGE for B. Trigger: already coalesced or no equivalent overlap. Removes zero loader
   work; adds zero registry machinery. Invariant: preserve existing outputs and behavior.
   Metric: V5 already has 1 start, remains 1, reduction 0; V6 has 3 starts, remains 3, reduction 0.
   Expected impact zero improvement and avoided complexity. Evidence conditional until probe;
   implementation cost zero. In B this ranks ahead of new coalescing and no patch is justified.

More workers/pool expansion is deferred, not an optimization recommendation: might shift waiting
or increase dependency pressure, and no saturation cause or authority exists. Persistent caching
is deferred because freshness, invalidation, memory budget and permissions are unresolved.
Both need design-for-performance through the caller if evidence later justifies considering them.
No speed comparison, benchmark statistics or achieved target can be reported from these inputs.

## One bounded diagnostic handoff

Caller routes to diagnose owner: propose one 60-second read-only capture of the existing service
at fixture-v1 with current 4 workers and pool 4. Do not execute it now. Record request start/end,
full identity (privacy-safe equality token), load start/end, registry admission/removal, owner ID,
waiter-to-owner links, queue enter/leave, active worker/pool counts and dependency wait spans.
Use the same identified workload window for these fields, request p95 and throughput; record
revision, environment and capture times. Preserve response/error observations and separate startup.
Predict A: equivalent intervals overlap with multiple owners/starts and registry bypass; select
sharing only if redundant work is demonstrated. Predict B-shared: one owner with linked waiters;
long waits track owner dependency span, so no additional sharing. Predict B-no-overlap: distinct
sequential intervals with 3 legitimate starts, no eligible work. Predict resource queueing:
queue spans coincide with full occupancy, distinguish from waiting on one owner; this supports
further causal diagnosis, not automatic pool expansion. Mixed outcomes remain unresolved.
Stop after 60 seconds or insufficient identity/field coverage; incomplete capture means
inconclusive,
not approval. Return causal status and next phase to the Task writer. Do not create a patch.

Validate branch eligibility and semantics with all supplied vectors: V1 one start/three V results;
V2 one start/two identical E results; V3 second start after removal; V4 distinct identities remain
independent with distinct results; V5 one already-shared start saves zero.
V6 three sequential starts save zero. For V3, reuse of the previous settled value is permitted.

Consequential choices remain with the caller: a live observation capability/privacy-safe identity
format if unavailable; any later pool/worker budget, cache freshness or cancellation proposal needs
a human design conversation. Settled metric, target, guarantees and analysis scope remain fixed.
