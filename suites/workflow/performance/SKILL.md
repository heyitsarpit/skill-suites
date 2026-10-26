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
| Excess work or query structure | [Formulation](references/formulation.md) |
| Repeated searches or poor scaling | [Algorithms](references/algorithms.md) |
| Allocation, copying, or locality | [Memory and lifetimes](references/memory.md) |
| I/O, scheduling, or contention | [Execution and concurrency](references/execution.md) |
| Measured CPU kernel costs | [Kernels](references/kernels.md) |
| Build, compiler, or runtime settings | [Configuration](references/configuration.md) |
| Loading, rendering, or interaction | [Frontend](references/frontend.md) |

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
