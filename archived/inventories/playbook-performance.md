# Inventory: playbook-performance

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Own the Perf issue slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/perf-issue.md:3 | rule |
| I2 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/perf-issue.md:3 | rule |
| I3 | Use `coordination-policy` for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/perf-issue.md:4-5 | routing |
| I4 | Measure the bottleneck. | archived/workflow/playbooks-v1/perf-issue.md:7 | step |
| I5 | Make one justified change. | archived/workflow/playbooks-v1/perf-issue.md:7 | step |
| I6 | Check correctness. | archived/workflow/playbooks-v1/perf-issue.md:7 | step |
| I7 | Check the complete-path gain. | archived/workflow/playbooks-v1/perf-issue.md:7-8 | step |
| I8 | Continued tuning belongs to Hillclimb. | archived/workflow/playbooks-v1/perf-issue.md:9 | routing |
| I9 | Before measurements, give `agent:task-designer` to-task to create or reuse the owning Task. | archived/workflow/playbooks-v1/perf-issue.md:11-12 | routing |
| I10 | Record the workload. | archived/workflow/playbooks-v1/perf-issue.md:13 | step |
| I11 | Record the metric. | archived/workflow/playbooks-v1/perf-issue.md:13 | step |
| I12 | Record the behavior. | archived/workflow/playbooks-v1/perf-issue.md:13 | step |
| I13 | Record the budget. | archived/workflow/playbooks-v1/perf-issue.md:13 | step |
| I14 | Record acceptance. | archived/workflow/playbooks-v1/perf-issue.md:13 | step |
| I15 | Give `agent:experiment-author` responsibility for fixing the workload, symptom, metric, required behavior, and target from the conversation or Task. | archived/workflow/playbooks-v1/perf-issue.md:15-16 | routing |
| I16 | Capture a representative baseline. | archived/workflow/playbooks-v1/perf-issue.md:16 | step |
| I17 | Apply `benchmark-checklist` before relying on any comparison. | archived/workflow/playbooks-v1/perf-issue.md:16-17 | routing |
| I18 | Record actual work as well as time. | archived/workflow/playbooks-v1/perf-issue.md:18 | step |
| I19 | Record errors as well as time. | archived/workflow/playbooks-v1/perf-issue.md:18 | step |
| I20 | Give `agent:performance-analyst` responsibility for using `optimize-software` to trace limiting costs and select candidates. | archived/workflow/playbooks-v1/perf-issue.md:19-20 | routing |
| I21 | Apply work reduction before cheapening remaining work. | archived/workflow/playbooks-v1/perf-issue.md:20-21 | step |
| I22 | Remove unused work. | archived/workflow/playbooks-v1/perf-issue.md:21 | step |
| I23 | Narrow work. | archived/workflow/playbooks-v1/perf-issue.md:21-22 | step |
| I24 | Reuse valid results. | archived/workflow/playbooks-v1/perf-issue.md:22 | step |
| I25 | Then consider deferral. | archived/workflow/playbooks-v1/perf-issue.md:22-23 | step |
| I26 | Then consider concurrency. | archived/workflow/playbooks-v1/perf-issue.md:22-23 | step |
| I27 | Then consider kernels. | archived/workflow/playbooks-v1/perf-issue.md:22-23 | step |
| I28 | Give `agent:performance-designer` responsibility for choosing one justified attempt. | archived/workflow/playbooks-v1/perf-issue.md:24 | routing |
| I29 | State removed work. | archived/workflow/playbooks-v1/perf-issue.md:24-25 | step |
| I30 | State added costs. | archived/workflow/playbooks-v1/perf-issue.md:24-25 | step |
| I31 | State correctness. | archived/workflow/playbooks-v1/perf-issue.md:25 | step |
| I32 | State freshness. | archived/workflow/playbooks-v1/perf-issue.md:25 | step |
| I33 | State memory. | archived/workflow/playbooks-v1/perf-issue.md:25 | step |
| I34 | Return consequential contract changes to the coordinator for `to-spec`. | archived/workflow/playbooks-v1/perf-issue.md:25-26 | routing |
| I35 | Give `agent:spec-author` author guidance through `to-spec`. | archived/workflow/playbooks-v1/perf-issue.md:26-27 | routing |
| I36 | Give `agent:workflow-coordinator` responsibility for delegating the bounded change through `execute-task`. | archived/workflow/playbooks-v1/perf-issue.md:28 | routing |
| I37 | Give `agent:implementer` its method through `implement-task`. | archived/workflow/playbooks-v1/perf-issue.md:29 | routing |
| I38 | Declare compatible worker reuse. | archived/workflow/playbooks-v1/perf-issue.md:30 | step |
| I39 | The coordinator may implement compatible bounded work. | archived/workflow/playbooks-v1/perf-issue.md:31 | exception |
| I40 | Preserve independent measurement. | archived/workflow/playbooks-v1/perf-issue.md:31 | rule |
| I41 | Do not stack unmeasured changes. | archived/workflow/playbooks-v1/perf-issue.md:32 | rule |
| I42 | Preserve unrelated edits. | archived/workflow/playbooks-v1/perf-issue.md:32 | rule |
| I43 | Keep `agent:measurement-checker` independent of the implementer. | archived/workflow/playbooks-v1/perf-issue.md:33 | rule |
| I44 | Compare the complete path at baseline and final revisions under comparable conditions. | archived/workflow/playbooks-v1/perf-issue.md:33-35 | step |
| I45 | Check all promised results. | archived/workflow/playbooks-v1/perf-issue.md:35 | step |
| I46 | Check ordering. | archived/workflow/playbooks-v1/perf-issue.md:35 | step |
| I47 | Check persistence. | archived/workflow/playbooks-v1/perf-issue.md:35 | step |
| I48 | Check regressions. | archived/workflow/playbooks-v1/perf-issue.md:35 | step |
| I49 | Keep only justified gains. | archived/workflow/playbooks-v1/perf-issue.md:36 | rule |
| I50 | Return product failures to the implementer. | archived/workflow/playbooks-v1/perf-issue.md:36 | routing |
| I51 | Return missing-test failures to the implementer. | archived/workflow/playbooks-v1/perf-issue.md:36 | routing |
| I52 | Return harness defects to their author. | archived/workflow/playbooks-v1/perf-issue.md:36-37 | routing |
| I53 | Return contract gaps to step 3. | archived/workflow/playbooks-v1/perf-issue.md:37 | routing |
| I54 | Recheck repaired snapshots before keeping the change. | archived/workflow/playbooks-v1/perf-issue.md:37-38 | step |
| I55 | The coordinator stops when the bounded pass ends or its target is proved. | archived/workflow/playbooks-v1/perf-issue.md:39 | rule |
| I56 | For requested continued attempts, transfer the run contract and evidence to Hillclimb. | archived/workflow/playbooks-v1/perf-issue.md:40 | routing |
| I57 | Do not quietly change the metric. | archived/workflow/playbooks-v1/perf-issue.md:40-41 | rule |
| I58 | Give `agent:record-writer` responsibility for returning Task evidence, uncertainty, and the primary comparison. | archived/workflow/playbooks-v1/perf-issue.md:42 | routing |
| I59 | Assign `agent:delivery-operator` the comparison and applicable Opening a PR steps only for granted publication. | archived/workflow/playbooks-v1/perf-issue.md:43-44 | routing |
| I60 | Reply with the workload. | archived/workflow/playbooks-v1/perf-issue.md:46 | step |
| I61 | Reply with baseline → final and units. | archived/workflow/playbooks-v1/perf-issue.md:46 | step |
| I62 | Reply with completed work. | archived/workflow/playbooks-v1/perf-issue.md:46 | step |
| I63 | Reply with correctness. | archived/workflow/playbooks-v1/perf-issue.md:46 | step |
| I64 | Reply with tradeoffs. | archived/workflow/playbooks-v1/perf-issue.md:46 | step |
| I65 | Reply with evidence. | archived/workflow/playbooks-v1/perf-issue.md:46 | step |
| I66 | Own one tuning run as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/hillclimb.md:3 | rule |
| I67 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/hillclimb.md:3 | rule |
| I68 | Use `coordination-policy` for dispatch and handoffs. | archived/workflow/playbooks-v1/hillclimb.md:4 | routing |
| I69 | Keep the experiment loop with the coordinator. | archived/workflow/playbooks-v1/hillclimb.md:5 | rule |
| I70 | Give workers only their assigned experiment sections. | archived/workflow/playbooks-v1/hillclimb.md:5 | rule |
| I71 | Give `agent:task-designer` to-task to create or reuse an owning Task before harness construction, benchmarking, or code changes. | archived/workflow/playbooks-v1/hillclimb.md:7-9 | routing |
| I72 | Record the workload. | archived/workflow/playbooks-v1/hillclimb.md:9 | step |
| I73 | Record the metric. | archived/workflow/playbooks-v1/hillclimb.md:9 | step |
| I74 | Record the invariants. | archived/workflow/playbooks-v1/hillclimb.md:9 | step |
| I75 | Record the budget. | archived/workflow/playbooks-v1/hillclimb.md:9 | step |
| I76 | Record the stopping condition. | archived/workflow/playbooks-v1/hillclimb.md:9 | step |
| I77 | Keep an unknown target proposed. | archived/workflow/playbooks-v1/hillclimb.md:9-10 | qualifier |
| I78 | Use the `hillclimb` skill with bounded workers to establish evidence. | archived/workflow/playbooks-v1/hillclimb.md:11 | routing |
| I79 | Assign `agent:experiment-author` harness construction and candidate proposals. | archived/workflow/playbooks-v1/hillclimb.md:12 | routing |
| I80 | Assign `agent:measurement-checker` to independently check sensitivity, baseline, and comparisons. | archived/workflow/playbooks-v1/hillclimb.md:13 | routing |
| I81 | Report the checked baseline through Workflow before optimization. | archived/workflow/playbooks-v1/hillclimb.md:14 | step |
| I82 | Report the proposed target through Workflow before optimization. | archived/workflow/playbooks-v1/hillclimb.md:14 | step |
| I83 | Resolve reserved target choices through Workflow. | archived/workflow/playbooks-v1/hillclimb.md:15 | step |
| I84 | Reuse a current baseline only under matching conditions. | archived/workflow/playbooks-v1/hillclimb.md:15 | qualifier |
| I85 | Assign `agent:implementer` one isolated attempt at a time. | archived/workflow/playbooks-v1/hillclimb.md:16 | routing |
| I86 | Assign `agent:record-writer` the Task ledger through the `hillclimb` skill. | archived/workflow/playbooks-v1/hillclimb.md:17 | routing |
| I87 | Keep accepted baselines and evidence. | archived/workflow/playbooks-v1/hillclimb.md:18 | step |
| I88 | Rejected attempts never advance the baseline. | archived/workflow/playbooks-v1/hillclimb.md:18-19 | rule |
| I89 | Inconclusive attempts never advance the baseline. | archived/workflow/playbooks-v1/hillclimb.md:18-19 | rule |
| I90 | Return changes to guarantees to contract design before dependent tuning. | archived/workflow/playbooks-v1/hillclimb.md:20 | routing |
| I91 | Stop at the target, budget, hold, or demonstrated dead end. | archived/workflow/playbooks-v1/hillclimb.md:21 | rule |
| I92 | Return an unmet target honestly. | archived/workflow/playbooks-v1/hillclimb.md:22 | rule |
| I93 | Reconcile workers before scratch cleanup. | archived/workflow/playbooks-v1/hillclimb.md:22 | step |
| I94 | Retain the ledger before scratch cleanup. | archived/workflow/playbooks-v1/hillclimb.md:22 | step |
| I95 | Use applicable Autonomous run continuation controls only when needed. | archived/workflow/playbooks-v1/hillclimb.md:23 | qualifier |
| I96 | Give `agent:delivery-operator` PR delivery steps only within the grant. | archived/workflow/playbooks-v1/hillclimb.md:24 | routing |
| I97 | Reply to Workflow with the metric. | archived/workflow/playbooks-v1/hillclimb.md:26 | step |
| I98 | Reply to Workflow with the checked baseline and final. | archived/workflow/playbooks-v1/hillclimb.md:26 | step |
| I99 | Reply to Workflow with the target. | archived/workflow/playbooks-v1/hillclimb.md:26 | step |
| I100 | Reply to Workflow with the delta. | archived/workflow/playbooks-v1/hillclimb.md:26 | step |
| I101 | Reply to Workflow with attempt verdict counts. | archived/workflow/playbooks-v1/hillclimb.md:26 | step |
| I102 | Reply to Workflow with revisions. | archived/workflow/playbooks-v1/hillclimb.md:27 | step |
| I103 | Reply to Workflow with the Task ledger. | archived/workflow/playbooks-v1/hillclimb.md:27 | step |
| I104 | Reply to Workflow with evidence. | archived/workflow/playbooks-v1/hillclimb.md:27 | step |
| I105 | Reply to Workflow with the remaining gap. | archived/workflow/playbooks-v1/hillclimb.md:27 | step |
| I106 | Reply to Workflow with the next boundary. | archived/workflow/playbooks-v1/hillclimb.md:27 | step |