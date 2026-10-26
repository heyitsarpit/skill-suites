# Inventory: playbook-fix

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Own this slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/bug-fix.md:3 | routing |
| I2 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/bug-fix.md:3 | routing |
| I3 | Use the `coordination-policy` skill for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/bug-fix.md:3 | routing |
| I4 | Reproduce the failure. | archived/workflow/playbooks-v1/bug-fix.md:7 | step |
| I5 | Prove the cause. | archived/workflow/playbooks-v1/bug-fix.md:7 | step |
| I6 | Repair the bounded path. | archived/workflow/playbooks-v1/bug-fix.md:7 | step |
| I7 | Check the original symptom after repair. | archived/workflow/playbooks-v1/bug-fix.md:7 | step |
| I8 | `agent:source-investigator` must recover the consumer's failing action. | archived/workflow/playbooks-v1/bug-fix.md:9 | step |
| I9 | `agent:source-investigator` must recover the expected final state. | archived/workflow/playbooks-v1/bug-fix.md:9 | step |
| I10 | Find the matching Task. | archived/workflow/playbooks-v1/bug-fix.md:9 | step |
| I11 | Find relevant contracts. | archived/workflow/playbooks-v1/bug-fix.md:10 | step |
| I12 | Reuse a valid supplied reproduction instead of restarting it. | archived/workflow/playbooks-v1/bug-fix.md:10 | exception |
| I13 | `agent:diagnostician` must use the `diagnose` skill on the real surface. | archived/workflow/playbooks-v1/bug-fix.md:12 | routing |
| I14 | Use an owned or authorized test state. | archived/workflow/playbooks-v1/bug-fix.md:12 | qualifier |
| I15 | Separate failure mechanisms with discriminating observations. | archived/workflow/playbooks-v1/bug-fix.md:13 | step |
| I16 | A plausible story is not a cause. | archived/workflow/playbooks-v1/bug-fix.md:13 | rule |
| I17 | If a fix already exists, compare it with the failing baseline before writing another. | archived/workflow/playbooks-v1/bug-fix.md:14 | exception |
| I18 | `agent:implementer` must plan the smallest repair justified by the evidence. | archived/workflow/playbooks-v1/bug-fix.md:16 | step |
| I19 | Apply the `fix-root-causes` skill. | archived/workflow/playbooks-v1/bug-fix.md:16 | routing |
| I20 | Return consequential contract gaps to the coordinator for `to-spec`. | archived/workflow/playbooks-v1/bug-fix.md:17 | routing |
| I21 | An enforcement defect needs no new guarantee. | archived/workflow/playbooks-v1/bug-fix.md:18 | exception |
| I22 | `agent:workflow-coordinator` must draft or reuse the owning Task before resolving contract gaps. | archived/workflow/playbooks-v1/bug-fix.md:20 | step |
| I23 | If the Task is missing, give `agent:task-designer` `to-task`. | archived/workflow/playbooks-v1/bug-fix.md:20 | exception |
| I24 | Resolve consequential gaps with `to-spec`. | archived/workflow/playbooks-v1/bug-fix.md:23 | routing |
| I25 | `agent:spec-author` receives author guidance. | archived/workflow/playbooks-v1/bug-fix.md:23 | routing |
| I26 | Refine the Task against settled contracts. | archived/workflow/playbooks-v1/bug-fix.md:24 | step |
| I27 | Require readiness before code repair. | archived/workflow/playbooks-v1/bug-fix.md:25 | step |
| I28 | Give `agent:implementer` the cause. | archived/workflow/playbooks-v1/bug-fix.md:26 | step |
| I29 | Give `agent:implementer` the original repro. | archived/workflow/playbooks-v1/bug-fix.md:26 | step |
| I30 | Give `agent:implementer` the settled contract. | archived/workflow/playbooks-v1/bug-fix.md:26 | step |
| I31 | Give `agent:implementer` the write paths. | archived/workflow/playbooks-v1/bug-fix.md:27 | step |
| I32 | Give `agent:implementer` the pass predicate. | archived/workflow/playbooks-v1/bug-fix.md:27 | step |
| I33 | Use the `execute-task` skill. | archived/workflow/playbooks-v1/bug-fix.md:27 | routing |
| I34 | Give the worker its method using the `implement-task` skill. | archived/workflow/playbooks-v1/bug-fix.md:28 | routing |
| I35 | A specialist returns additional assignment needs to `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/bug-fix.md:28 | routing |
| I36 | `agent:runtime-operator` must run the original repro at the final revision. | archived/workflow/playbooks-v1/bug-fix.md:31 | step |
| I37 | The original repro must fail before the repair for the stated reason. | archived/workflow/playbooks-v1/bug-fix.md:31 | qualifier |
| I38 | The original repro must pass after the repair for the stated reason. | archived/workflow/playbooks-v1/bug-fix.md:31 | qualifier |
| I39 | Exercise affected public behavior. | archived/workflow/playbooks-v1/bug-fix.md:32 | step |
| I40 | Exercise necessary recovery. | archived/workflow/playbooks-v1/bug-fix.md:32 | step |
| I41 | Do not substitute an easier path. | archived/workflow/playbooks-v1/bug-fix.md:32 | rule |
| I42 | `agent:acceptance-checker` must apply Task acceptance checking using the `check-task` skill. | archived/workflow/playbooks-v1/bug-fix.md:34 | routing |
| I43 | Return failures to their owner. | archived/workflow/playbooks-v1/bug-fix.md:34 | routing |
| I44 | Return missing independent review to the coordinator for review using the `review` skill. | archived/workflow/playbooks-v1/bug-fix.md:35 | routing |
| I45 | Recheck changed evidence. | archived/workflow/playbooks-v1/bug-fix.md:36 | step |
| I46 | `agent:record-writer` records findings throughout. | archived/workflow/playbooks-v1/bug-fix.md:36 | step |
| I47 | `agent:record-writer` marks done only after required gates pass. | archived/workflow/playbooks-v1/bug-fix.md:38 | qualifier |
| I48 | Return defects to step 4. | archived/workflow/playbooks-v1/bug-fix.md:38 | routing |
| I49 | Return contract gaps to step 3. | archived/workflow/playbooks-v1/bug-fix.md:39 | routing |
| I50 | Return missing reproduction evidence to step 2. | archived/workflow/playbooks-v1/bug-fix.md:40 | routing |
| I51 | Recheck repaired snapshots before completion. | archived/workflow/playbooks-v1/bug-fix.md:40 | step |
| I52 | Preserve the original symptom. | archived/workflow/playbooks-v1/bug-fix.md:41 | rule |
| I53 | Preserve acceptance. | archived/workflow/playbooks-v1/bug-fix.md:41 | rule |
| I54 | For granted PR publication, `agent:delivery-operator` receives applicable [Opening a PR](opening-a-pr.md) steps from this owner. | archived/workflow/playbooks-v1/bug-fix.md:42 | routing |
| I55 | Otherwise, return the verified patch. | archived/workflow/playbooks-v1/bug-fix.md:43 | exception |
| I56 | Commit only within the run's authority. | archived/workflow/playbooks-v1/bug-fix.md:44 | qualifier |
| I57 | The reply includes the failure. | archived/workflow/playbooks-v1/bug-fix.md:46 | rule |
| I58 | The reply includes the demonstrated cause. | archived/workflow/playbooks-v1/bug-fix.md:46 | rule |
| I59 | The reply includes the repair. | archived/workflow/playbooks-v1/bug-fix.md:46 | rule |
| I60 | The reply includes before/after evidence. | archived/workflow/playbooks-v1/bug-fix.md:46 | rule |
| I61 | The reply includes the revision. | archived/workflow/playbooks-v1/bug-fix.md:47 | rule |
| I62 | The reply includes unresolved limits. | archived/workflow/playbooks-v1/bug-fix.md:47 | rule |
| I63 | Own this slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/runtime-forensics.md:3 | routing |
| I64 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/runtime-forensics.md:3 | routing |
| I65 | Use the `coordination-policy` skill for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/runtime-forensics.md:3 | routing |
| I66 | Capture the live symptom. | archived/workflow/playbooks-v1/runtime-forensics.md:7 | step |
| I67 | Narrow the causes. | archived/workflow/playbooks-v1/runtime-forensics.md:7 | step |
| I68 | Test the strongest mechanism with a probe. | archived/workflow/playbooks-v1/runtime-forensics.md:7 | step |
| I69 | Return a cited diagnosis or the next observation. | archived/workflow/playbooks-v1/runtime-forensics.md:8 | step |
| I70 | Production repair is a separate authorized phase. | archived/workflow/playbooks-v1/runtime-forensics.md:8 | qualifier |
| I71 | `agent:diagnostician` must name the symptom. | archived/workflow/playbooks-v1/runtime-forensics.md:10 | step |
| I72 | `agent:diagnostician` must name the revision. | archived/workflow/playbooks-v1/runtime-forensics.md:10 | step |
| I73 | `agent:diagnostician` must name the running instance. | archived/workflow/playbooks-v1/runtime-forensics.md:10 | step |
| I74 | `agent:diagnostician` must name the workload. | archived/workflow/playbooks-v1/runtime-forensics.md:10 | step |
| I75 | `agent:diagnostician` must name the observation that matters. | archived/workflow/playbooks-v1/runtime-forensics.md:10 | step |
| I76 | Resolve the matching UI, CLI, service, or library surface. | archived/workflow/playbooks-v1/runtime-forensics.md:11 | step |
| I77 | Resolve owned test state. | archived/workflow/playbooks-v1/runtime-forensics.md:11 | step |
| I78 | `agent:diagnostician` must use the `diagnose` skill in live mode. | archived/workflow/playbooks-v1/runtime-forensics.md:12 | routing |
| I79 | Capture a profile appropriate to the symptom. | archived/workflow/playbooks-v1/runtime-forensics.md:12 | example |
| I80 | Capture a heap appropriate to the symptom. | archived/workflow/playbooks-v1/runtime-forensics.md:13 | example |
| I81 | Capture a trace appropriate to the symptom. | archived/workflow/playbooks-v1/runtime-forensics.md:13 | example |
| I82 | Capture a blocked state appropriate to the symptom. | archived/workflow/playbooks-v1/runtime-forensics.md:13 | example |
| I83 | Label instrumentation overhead. | archived/workflow/playbooks-v1/runtime-forensics.md:13 | step |
| I84 | Label incomplete access. | archived/workflow/playbooks-v1/runtime-forensics.md:14 | step |
| I85 | `agent:evidence-synthesizer` must reduce large artifacts through bounded inspection. | archived/workflow/playbooks-v1/runtime-forensics.md:15 | step |
| I86 | Keep pivotal evidence. | archived/workflow/playbooks-v1/runtime-forensics.md:15 | step |
| I87 | Keep source attribution. | archived/workflow/playbooks-v1/runtime-forensics.md:16 | step |
| I88 | Keep original captures. | archived/workflow/playbooks-v1/runtime-forensics.md:16 | step |
| I89 | `agent:diagnostician` must test the strongest mechanism with a discriminating probe. | archived/workflow/playbooks-v1/runtime-forensics.md:17 | step |
| I90 | Run the probe in an owned disposable environment. | archived/workflow/playbooks-v1/runtime-forensics.md:18 | qualifier |
| I91 | Distinguish a hot frame from a demonstrated cause. | archived/workflow/playbooks-v1/runtime-forensics.md:18 | qualifier |
| I92 | Distinguish a retaining path from a demonstrated cause. | archived/workflow/playbooks-v1/runtime-forensics.md:18 | qualifier |
| I93 | Distinguish a temporal correlation from a demonstrated cause. | archived/workflow/playbooks-v1/runtime-forensics.md:19 | qualifier |
| I94 | Return inconclusive probes to the diagnostician with the competing explanations. | archived/workflow/playbooks-v1/runtime-forensics.md:19 | routing |
| I95 | Repeat the cheapest distinguishing probe within budget. | archived/workflow/playbooks-v1/runtime-forensics.md:20 | qualifier |
| I96 | Retain failed evidence. | archived/workflow/playbooks-v1/runtime-forensics.md:20 | step |
| I97 | `agent:diagnostician` must return the diagnosis. | archived/workflow/playbooks-v1/runtime-forensics.md:21 | step |
| I98 | `agent:diagnostician` must return probe evidence. | archived/workflow/playbooks-v1/runtime-forensics.md:21 | step |
| I99 | If inconclusive, `agent:diagnostician` must return the next observation. | archived/workflow/playbooks-v1/runtime-forensics.md:21 | qualifier |
| I100 | When independent checking is selected, `agent:acceptance-checker` assesses the final causal claim. | archived/workflow/playbooks-v1/runtime-forensics.md:23 | qualifier |
| I101 | When independent checking is selected, `agent:acceptance-checker` assesses the evidence before handback. | archived/workflow/playbooks-v1/runtime-forensics.md:23 | qualifier |
| I102 | `agent:resource-operator` cleans up owned instrumentation. | archived/workflow/playbooks-v1/runtime-forensics.md:25 | step |
| I103 | `agent:resource-operator` cleans up owned processes. | archived/workflow/playbooks-v1/runtime-forensics.md:25 | step |
| I104 | Preserve revision-bound evidence before removing temporary state. | archived/workflow/playbooks-v1/runtime-forensics.md:25 | qualifier |
| I105 | For an already-authorized repair, carry evidence to [Bug fix](bug-fix.md) or [Perf issue](perf-issue.md). | archived/workflow/playbooks-v1/runtime-forensics.md:27 | routing |
| I106 | Otherwise, stop at findings. | archived/workflow/playbooks-v1/runtime-forensics.md:28 | exception |
| I107 | The reply includes the signal. | archived/workflow/playbooks-v1/runtime-forensics.md:30 | rule |
| I108 | The reply includes the mechanism or hypothesis. | archived/workflow/playbooks-v1/runtime-forensics.md:30 | rule |
| I109 | The reply includes the decisive observation. | archived/workflow/playbooks-v1/runtime-forensics.md:30 | rule |
| I110 | The reply includes the source. | archived/workflow/playbooks-v1/runtime-forensics.md:30 | rule |
| I111 | The reply includes capture paths. | archived/workflow/playbooks-v1/runtime-forensics.md:30 | rule |
| I112 | The reply includes limitations. | archived/workflow/playbooks-v1/runtime-forensics.md:31 | rule |
| I113 | Own this slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/trace-forensics.md:3 | routing |
| I114 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/trace-forensics.md:3 | routing |
| I115 | Use the `coordination-policy` skill for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/trace-forensics.md:3 | routing |
| I116 | The supplied artifact is a fixed dataset. | archived/workflow/playbooks-v1/trace-forensics.md:7 | definition |
| I117 | Live reproduction is a different phase. | archived/workflow/playbooks-v1/trace-forensics.md:7 | qualifier |
| I118 | `agent:diagnostician` must identify the format. | archived/workflow/playbooks-v1/trace-forensics.md:9 | step |
| I119 | `agent:diagnostician` must identify the capture conditions. | archived/workflow/playbooks-v1/trace-forensics.md:9 | step |
| I120 | `agent:diagnostician` must identify the revision. | archived/workflow/playbooks-v1/trace-forensics.md:10 | step |
| I121 | `agent:diagnostician` must identify the time range. | archived/workflow/playbooks-v1/trace-forensics.md:10 | step |
| I122 | `agent:diagnostician` must identify available symbols. | archived/workflow/playbooks-v1/trace-forensics.md:10 | step |
| I123 | Missing provenance limits attribution. | archived/workflow/playbooks-v1/trace-forensics.md:10 | qualifier |
| I124 | Record missing provenance instead of guessing a current source line. | archived/workflow/playbooks-v1/trace-forensics.md:10 | exception |
| I125 | `agent:diagnostician` must use captured-artifact diagnosis using the `diagnose` skill. | archived/workflow/playbooks-v1/trace-forensics.md:12 | routing |
| I126 | Convert large data into a queryable shape using existing tools. | archived/workflow/playbooks-v1/trace-forensics.md:13 | step |
| I127 | Keep originals. | archived/workflow/playbooks-v1/trace-forensics.md:14 | step |
| I128 | Keep location maps. | archived/workflow/playbooks-v1/trace-forensics.md:14 | step |
| I129 | `agent:evidence-synthesizer` must narrow to the costly path, retained object, wait chain, or observed transition. | archived/workflow/playbooks-v1/trace-forensics.md:15 | step |
| I130 | Return useful partition boundaries to the coordinator. | archived/workflow/playbooks-v1/trace-forensics.md:16 | routing |
| I131 | Inspect decisive evidence. | archived/workflow/playbooks-v1/trace-forensics.md:16 | step |
| I132 | `agent:source-investigator` must map evidence through the capture's symbols and matching revision. | archived/workflow/playbooks-v1/trace-forensics.md:17 | step |
| I133 | Resolve missing symbols where possible. | archived/workflow/playbooks-v1/trace-forensics.md:18 | qualifier |
| I134 | A frame without attribution remains an explicit gap. | archived/workflow/playbooks-v1/trace-forensics.md:18 | qualifier |
| I135 | `agent:acceptance-checker` must compare paired captures only under comparable conditions. | archived/workflow/playbooks-v1/trace-forensics.md:19 | qualifier |
| I136 | State whether the result proves a mechanism, supports a hypothesis, or requires a live discriminating probe. | archived/workflow/playbooks-v1/trace-forensics.md:20 | step |
| I137 | Do not run that probe during an artifact-only request. | archived/workflow/playbooks-v1/trace-forensics.md:21 | exception |
| I138 | Return missing attribution to the assigned investigator or diagnostician. | archived/workflow/playbooks-v1/trace-forensics.md:22 | routing |
| I139 | Return unsupported claims to the assigned investigator or diagnostician. | archived/workflow/playbooks-v1/trace-forensics.md:22 | routing |
| I140 | Recheck revised findings within budget. | archived/workflow/playbooks-v1/trace-forensics.md:23 | qualifier |
| I141 | Retain unresolved provenance as a limitation. | archived/workflow/playbooks-v1/trace-forensics.md:23 | qualifier |
| I142 | `agent:workflow-coordinator` must return cited findings. | archived/workflow/playbooks-v1/trace-forensics.md:24 | step |
| I143 | If live diagnosis or repair was also requested, transfer the capture and uncertainty to Runtime forensics, Bug fix, or Perf issue. | archived/workflow/playbooks-v1/trace-forensics.md:24 | routing |
| I144 | Transfer the capture and uncertainty without repeating settled analysis. | archived/workflow/playbooks-v1/trace-forensics.md:25 | qualifier |
| I145 | The reply includes capture identity. | archived/workflow/playbooks-v1/trace-forensics.md:28 | rule |
| I146 | The reply includes the queried finding. | archived/workflow/playbooks-v1/trace-forensics.md:28 | rule |
| I147 | The reply includes source attribution. | archived/workflow/playbooks-v1/trace-forensics.md:29 | rule |
| I148 | The reply includes confidence. | archived/workflow/playbooks-v1/trace-forensics.md:29 | rule |
| I149 | The reply includes derivatives. | archived/workflow/playbooks-v1/trace-forensics.md:29 | rule |
| I150 | The reply includes the next check. | archived/workflow/playbooks-v1/trace-forensics.md:29 | rule |