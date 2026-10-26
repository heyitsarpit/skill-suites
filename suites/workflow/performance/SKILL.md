---
name: performance
description: >-
  Find performance costs, select justified candidates, and validate bounded improvements.
  Use for slow software, performance reviews, optimization plans, or hardware-aware tuning.
  Hillclimb owns sustained experiments; performance owns architectural judgment.
metadata:
  kind: procedure
---

# Optimize Software

Remove work at the limiting cost, then measure the complete path.
Preserve the required result; prove requested improvements.

## 1. Establish the objective

Read the supplied Task, commitments, current changes, and measurements. Stay within the assigned
analysis or implementation scope.
Confirm the metric, target, workload, environment, guarantees, run budget, and stopping condition.
Return consequential missing choices to the human. For unresolved
architecture or resource budgets, apply `performance`; reuse settled design decisions.
Reuse settled targets and evidence; do not change the metric. Use `principle-design-for-verification` for targets and evidence.

## 2. Locate the limiting cost

Trace data flow and profile representative workloads.
Distinguish computation, memory latency/bandwidth, I/O, allocation, coordination, and excess work.
Use `diagnose` for missing causal evidence.
Label unmeasured architectural costs as predictions. Use `check-benchmark`
before relying on a comparison.

## 3. Derive candidates from structure

When candidate selection needs stronger methods or evidence, use `reimagine-depth` to
propose a stronger investigation brief within the agreed scope.

Identify ordering, repetition, bounded values, selective predicates, and actual field access.
Use
`performance` to derive and compose
reductions before consulting the catalogue.
Follow measured limits; do not apply every technique.

| Limiting cost or opportunity | Read |
|---|---|
| Excess work or query structure | [Formulation](references/techniques/formulation.md) |
| Repeated searches or poor scaling | [Algorithms](references/techniques/algorithms.md) |
| Allocation, copying, or locality | [Memory and lifetimes](references/techniques/memory.md) |
| I/O, scheduling, or contention | [Execution and concurrency](references/techniques/execution.md) |
| Measured CPU kernel costs | [Kernels](references/techniques/kernels.md) |
| Build, compiler, or runtime settings | [Configuration](references/techniques/configuration.md) |
| Loading, rendering, or interaction | [Frontend](references/techniques/frontend.md) |

For each candidate, state trigger, work removed, work added, invariant, and validation metric.
Rank by expected impact, evidence, and implementation cost. Choose one bounded next attempt.
Expose consequential contract proposals before dependent implementation.
Verify version-specific techniques against [relevant sources](references/sources.md).

## 4. Execute the requested work

For a review or plan, return ranked candidates and unresolved evidence; stop before implementation.
For authorized implementation, make one bounded change using implementation guidance (`execute-task`), including configured lint.
Use Task acceptance checks (`check-task`) on the final snapshot.
Keep required checking independent; unmet acceptance gates remain open.
Apply performance's composition checks when combining candidates. Use `policy-testing`
and [specialized checks](references/validation.md); separate diagnostic builds from
performance
runs.
Reject complexity without demonstrated benefit unless an explicit architectural contract requires
it.

## 5. Report and reconcile

Report comparisons using `check-benchmark`. Add
correctness results, tradeoffs, and limits; label unmeasured recommendations as hypotheses.
Reconcile material findings through `policy-records`.
Include evidence locations in the result. Update Task records only within
the authorized scope.

## Merged from `design-for-performance`

Verbatim content of the archived `design-for-performance` package. A later rewrite integrates it.

## Design for Performance

Model the workload before choosing representations, execution boundaries, and resource budgets.

### 1. Define the workload and budget

Name consumer operations, input distributions, query/update frequency, concurrency, and environment.
For changing inputs, record change size and the work each change invalidates.
Choose targets for startup, first result, completion, tail latency, throughput, memory, build time,
or cost. Preserve guarantees; expose consequential unknowns. Use `principle-design-for-verification`
for targets and diagnostics.

### 2. Account for work

When workload modeling or measurement needs stronger methods, use `reimagine-depth` to
propose a stronger investigation brief within the agreed scope.

Trace the critical path. Count repeated passes, allocations, retained bytes, copies, serialization,
boundary crossings, and waits. State growth with input size and concurrency.
For existing paths, measure queueing, locks, saturation, I/O, and dependency latency alongside
computation. Separate successful and failed operations; identify the limiting cost.
Label predicted costs as assumptions; use `prototype` for risky
choices.
Move nonessential work off the critical path only within freshness, deadline, and resource bounds.
Report shifted latency separately from reduced total work.

### 3. Exploit workload structure

Identify repetition, ordering, selective predicates, shared values, and localized changes.
Decide where work happens, what results are retained, and which changes invalidate them.
Use `performance` to discover and compose reductions.
Compare lifetime costs and retained resources against the workload and budgets.

Read relevant domain guides below; follow the whole path when it spans domains.
State why the strategy meets the workload and budgets; identify preconditions and alternatives.
Review persistent formats, APIs, and deployment constraints early; they are costly to reverse.

Use `policy-code-correctness` for ownership, lifetimes, and resource bounds.
For caches and concurrent work, define freshness, queue limits, retries, deadlines, cancellation,
and overload behavior where applicable. Use `policy-code-composition` for access
patterns, batching, and boundary
costs.

| Domain | Read |
|---|---|
| Terminal commands | [CLI](references/domains/cli.md) |
| Services and APIs | [Servers](references/domains/servers.md) |
| Queries and storage | [Databases](references/domains/databases.md) |
| Browser applications | [Websites](references/domains/websites.md) |
| Bulk data processing | [Pipelines](references/domains/pipelines.md) |
| Compilers and build systems | [Build tools](references/domains/build-tools.md) |
| Libraries and native kernels | [Libraries and kernels](references/domains/libraries-kernels.md) |
| Interactive native applications | [Desktop apps](references/domains/desktop.md) |

### 4. Verify semantics and performance

Preserve outputs, ordering, precision, overflow, null handling, consistency, durability,
cancellation, failure behavior, and memory safety. Under `policy-testing`, test relevant growth, skew, boundaries, stale results, overload, and partial
failures. Use `check-benchmark` for measured comparisons.
Pair targeted and end-to-end measures; include cold/warm behavior and retain useful regression
workloads.
Verify version-specific APIs and defaults before applying techniques.

### 5. Keep the design current

Return workload, budget, cost model, strategy, alternatives, guarantees, and verification.
Separate results from hypotheses; keep small findings brief.
Reconcile material commitments through
`policy-records`. Report changed-contract
proposals for Spec reconciliation.
Revisit contracts when workload or implementation changes.

## Merged from `work-reduction`

Verbatim content of the archived `work-reduction` package. A later rewrite integrates it.

## Work Reduction

Preserve the required result while reducing the work needed to produce it.
Reduce work before accelerating what remains.

### Discover reductions

Ask these questions before accelerating the remaining work. Follow the measured limiting cost.

| Question | Action | Required check |
|---|---|---|
| Must this work happen? | Eliminate it | Preserve required results and effects |
| Has equivalent work been done? | Share, reuse, or precompute | Match inputs and semantics |
| Can fewer inputs be examined? | Restrict traversal or candidates | Include every valid result |
| Can a cheap fact reject an input? | Filter before expensive work | Prevent false negatives |
| What changed? | Recompute affected state | Track dependencies and invalidation |
| What work remains? | Tune remaining work | Measure algorithm, data, and execution costs |

For each stage, state work removed, work added, and the invariant preserving the result.
Reject only inputs that cannot match; pass uncertain inputs through.
For stable per-input costs, a filter pays when `f + p * e < e`.
`f` is filter cost, `e` is full-operation cost, and `p` is the survivor fraction.
For approximate retrieval, preserve the agreed recall contract.
Reuse complete candidates from the same input state only when the new query cannot widen matches.

### Compose reductions

Trace what each stage passes to the next. Price later work against survivors, not original inputs.
Count shared savings once. Include each stage's setup, transfers, and maintenance.
Measure each filter on the inputs surviving earlier filters.
Check how one reduction changes another's benefit or cost:

- A selective filter leaves less work to parallelize.
- Precomputation saves query work but adds construction, updates, and retained state.
- A shared representation can remove copying and repeated validation across stages.

Measure individual changes, then remeasure the assembled path and locate its new limiting cost.
Verify the combined result; do not assume independent speedups multiply or add.

### Price retained work

For cached, precomputed, or incremental results, read [lifecycle costs](references/reduction-lifecycle.md).
Account for construction, updates, invalidation, rebuilds, and retained resources.
Keep latency, cumulative work, memory, and freshness budgets distinct.

### Apply the findings

Return proposed reductions, invariants, shifted costs, and evidence.
For architectural findings, see
`performance`. For measured-attempt
proposals, see `performance`. Reconcile material
findings through `policy-records`. Surface
changed-contract proposals before dependent implementation; use `to-spec`
when contract recording is in scope.

For an optional worked example, read [FSearch](references/fsearch.md).
