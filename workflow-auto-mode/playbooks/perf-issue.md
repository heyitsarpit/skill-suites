# Perf issue

**You own the measurement story. Find the limiting cost, reduce it, and prove the whole-path
result.**
This is a bounded performance problem. Continued tuning belongs to [Hillclimb](hillclimb.md).

1. Measurement owner: Fix the workload, symptom, metric, required behavior, and target from the
   conversation or Task. Capture a representative baseline. Apply
   [benchmark-checklist](../../benchmark-checklist/SKILL.md) before relying on any comparison;
   record actual work and errors as well as time.
2. Performance analyst: Use [optimize-software](../../optimize-software/SKILL.md) to trace limiting
   costs and select candidates. Apply [work reduction](../../work-reduction/SKILL.md) before
   cheapening remaining work: remove unused work, narrow it, reuse valid results, then consider
   deferral, concurrency, or kernels.
3. Designer: Choose one justified attempt. State removed work, added costs, correctness, freshness,
   and memory. Reconcile consequential contract changes through [to-spec](../../to-spec/SKILL.md).
4. Coordinator: Delegate the bounded change through [execute-task](../../execute-task/SKILL.md), or
   use the permitted inline path. Do not stack unmeasured changes. Preserve unrelated edits.
5. Measurement checker: Compare the complete path at baseline and final revisions under comparable
   conditions. Check all promised results, ordering, persistence, and regressions. Keep only
   justified gains.
6. Coordinator: Stop when the bounded pass ends or its target is proved. For requested continued
   attempts, transfer the run contract and evidence to Hillclimb. Do not quietly change the metric.
7. Record writer: Record Task evidence and uncertainty. Include the primary comparison in requested
   PR delivery through [Opening a PR](opening-a-pr.md).

**Reply:** workload, baseline → final with units, completed work, correctness, tradeoffs, evidence.
