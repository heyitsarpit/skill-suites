# Perf issue

Measure the bottleneck, make one justified change, then check correctness and the complete-path
gain.
Continued tuning belongs to [Hillclimb](hillclimb.md).

1. `agent:experiment-author`: Fix the workload, symptom, metric, required behavior, and target from
   the conversation or Task. Capture a representative baseline. Apply
   [benchmark-checklist](../../benchmark-checklist/SKILL.md) before relying on any comparison;
   record actual work and errors as well as time.
2. `agent:performance-analyst`: Use [optimize-software](../../optimize-software/SKILL.md) to trace
   limiting costs and select candidates. Apply [work reduction](../../work-reduction/SKILL.md)
   before cheapening remaining work: remove unused work, narrow it, reuse valid results, then
   consider deferral, concurrency, or kernels.
3. `agent:performance-designer`: Choose one justified attempt. State removed work, added costs,
   correctness, freshness, and memory. Return consequential contract changes to the coordinator for
   [to-spec](../../to-spec/SKILL.md).
   `agent:spec-author` receives [author guidance](../../to-spec/references/spec-author.md).
4. `agent:workflow-coordinator`: Delegate the bounded change through
   [execute-task](../../execute-task/SKILL.md). Give `agent:implementer`
   [its method](../../execute-task/references/implementer.md); declare compatible worker reuse.
   The coordinator does no implementation. Do not stack unmeasured changes; preserve unrelated
   edits.
5. `agent:measurement-checker`: Compare the complete path at baseline and final revisions under
   comparable conditions. Check all promised results, ordering, persistence, and regressions. Keep
   only justified gains.
6. `agent:workflow-coordinator`: Stop when the bounded pass ends or its target is proved. For
   requested continued attempts, transfer the run contract and evidence to Hillclimb. Do not quietly
   change the metric.
7. `agent:record-writer`: Record Task evidence and uncertainty. Include the primary comparison in
   requested PR delivery through [Opening a PR](opening-a-pr.md).

**Reply:** workload, baseline → final with units, completed work, correctness, tradeoffs, evidence.
