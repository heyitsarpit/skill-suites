# Inventory: playbook-plan

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Own this slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/multi-phase-plan.md:3 | routing |
| I2 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/multi-phase-plan.md:3 | rule |
| I3 | Use the `coordination-policy` skill for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/multi-phase-plan.md:4-5 | routing |
| I4 | Resolve intent. | archived/workflow/playbooks-v1/multi-phase-plan.md:7 | step |
| I5 | Investigate dependencies. | archived/workflow/playbooks-v1/multi-phase-plan.md:7 | step |
| I6 | Produce bounded phases with proof gates. | archived/workflow/playbooks-v1/multi-phase-plan.md:7 | step |
| I7 | A planning-only request ends at the requested planning artifacts: Plan, Tasks, or Specs. | archived/workflow/playbooks-v1/multi-phase-plan.md:8 | rule |
| I8 | Do not start execution unless authorized. | archived/workflow/playbooks-v1/multi-phase-plan.md:9 | rule |
| I9 | Assign `agent:planning-interviewer` to resolve unsettled consumer outcomes and constraints through planning. | archived/workflow/playbooks-v1/multi-phase-plan.md:11-12 | routing |
| I10 | Use the `planning` skill to resolve unsettled consumer outcomes and constraints. | archived/workflow/playbooks-v1/multi-phase-plan.md:11-12 | routing |
| I11 | Assign `agent:plan-writer` to record decisions through to-plan. | archived/workflow/playbooks-v1/multi-phase-plan.md:12-13 | routing |
| I12 | Use the `to-plan` skill to record decisions. | archived/workflow/playbooks-v1/multi-phase-plan.md:12-13 | routing |
| I13 | Reuse settled intent. | archived/workflow/playbooks-v1/multi-phase-plan.md:13 | rule |
| I14 | A mechanical bounded task needs no new program plan. | archived/workflow/playbooks-v1/multi-phase-plan.md:13-15 | exception |
| I15 | Require Plan approval before dependent preparation. | archived/workflow/playbooks-v1/multi-phase-plan.md:15 | rule |
| I16 | Reuse existing approval of unchanged content. | archived/workflow/playbooks-v1/multi-phase-plan.md:15-16 | exception |
| I17 | Record Plan Verification targets covering the agreed outcomes. | archived/workflow/playbooks-v1/multi-phase-plan.md:17 | step |
| I18 | Assign `agent:experiment-author` to offer a prototype for unresolved empirical choices. | archived/workflow/playbooks-v1/multi-phase-plan.md:18 | routing |
| I19 | Use the `prototype` skill for a prototype offered for unresolved empirical choices. | archived/workflow/playbooks-v1/multi-phase-plan.md:18-19 | routing |
| I20 | Offer the prototype with its question, estimate, and recommendation. | archived/workflow/playbooks-v1/multi-phase-plan.md:18-20 | step |
| I21 | Build the prototype only if chosen or already authorized. | archived/workflow/playbooks-v1/multi-phase-plan.md:19-20 | rule |
| I22 | Preserve unresolved gates. | archived/workflow/playbooks-v1/multi-phase-plan.md:20 | rule |
| I23 | Assign `agent:workflow-designer` to select phases and rigor using bounded run design. | archived/workflow/playbooks-v1/multi-phase-plan.md:21-22 | routing |
| I24 | Identify blocking first steps. | archived/workflow/playbooks-v1/multi-phase-plan.md:22-23 | step |
| I25 | Identify independent writes. | archived/workflow/playbooks-v1/multi-phase-plan.md:22-23 | step |
| I26 | Identify shared state. | archived/workflow/playbooks-v1/multi-phase-plan.md:22-23 | step |
| I27 | Identify integration. | archived/workflow/playbooks-v1/multi-phase-plan.md:22-23 | step |
| I28 | Identify real dependencies. | archived/workflow/playbooks-v1/multi-phase-plan.md:22-23 | step |
| I29 | When Module Requirements and implementation planning are requested, assign `agent:workflow-designer` to run Module design before decomposition. | archived/workflow/playbooks-v1/multi-phase-plan.md:24-25 | routing |
| I30 | Reuse settled contracts and design. | archived/workflow/playbooks-v1/multi-phase-plan.md:25 | rule |
| I31 | For behavior-only specification, use the `to-spec` skill without requiring implementation design. | archived/workflow/playbooks-v1/multi-phase-plan.md:26 | exception |
| I32 | Assign `agent:task-designer` to decompose with the `to-task` skill using the Plan and available Specs. | archived/workflow/playbooks-v1/multi-phase-plan.md:27-28 | routing |
| I33 | For each slice, name its inputs. | archived/workflow/playbooks-v1/multi-phase-plan.md:28-29 | step |
| I34 | For each slice, name its owner. | archived/workflow/playbooks-v1/multi-phase-plan.md:28-29 | step |
| I35 | For each slice, name its write scope. | archived/workflow/playbooks-v1/multi-phase-plan.md:28-29 | step |
| I36 | For each slice, name its executable steps. | archived/workflow/playbooks-v1/multi-phase-plan.md:28-29 | step |
| I37 | For each slice, name its expected results. | archived/workflow/playbooks-v1/multi-phase-plan.md:28-29 | step |
| I38 | For each slice, name its evidence. | archived/workflow/playbooks-v1/multi-phase-plan.md:28-29 | step |
| I39 | For each slice, name its prerequisites. | archived/workflow/playbooks-v1/multi-phase-plan.md:28-29 | step |
| I40 | Reuse existing Tasks. | archived/workflow/playbooks-v1/multi-phase-plan.md:29-30 | rule |
| I41 | Do not turn every layer into another Task or manager. | archived/workflow/playbooks-v1/multi-phase-plan.md:29-30 | rule |
| I42 | Refine Tasks after contract or design changes. | archived/workflow/playbooks-v1/multi-phase-plan.md:30 | rule |
| I43 | Standalone task drafting needs no new module design. | archived/workflow/playbooks-v1/multi-phase-plan.md:30 | exception |
| I44 | Check required verification has work. | archived/workflow/playbooks-v1/multi-phase-plan.md:31 | step |
| I45 | Check Invariants/tests support the required guarantees. | archived/workflow/playbooks-v1/multi-phase-plan.md:31 | step |
| I46 | Assign `agent:workflow-coordinator` to name the execution playbook and ceiling. | archived/workflow/playbooks-v1/multi-phase-plan.md:32-33 | routing |
| I47 | Name the execution playbook and ceiling as one of: Autonomous run for one target, Orchestrate for a standing program, Autopilot-full for independent landing, or Autopilot-stack for an ordered chain. | archived/workflow/playbooks-v1/multi-phase-plan.md:32-34 | example |
| I48 | Derive active roles and limits from the settled phases. | archived/workflow/playbooks-v1/multi-phase-plan.md:34-35 | rule |
| I49 | Use setup's model preferences. | archived/workflow/playbooks-v1/multi-phase-plan.md:35 | rule |
| I50 | The catalogue is not a launch list. | archived/workflow/playbooks-v1/multi-phase-plan.md:35 | qualifier |
| I51 | Assign `agent:verification-designer` to design proof on the actual surface. | archived/workflow/playbooks-v1/multi-phase-plan.md:36 | routing |
| I52 | Include regression and failure/recovery where the contract needs them. | archived/workflow/playbooks-v1/multi-phase-plan.md:36-37 | rule |
| I53 | Include performance budgets where relevant. | archived/workflow/playbooks-v1/multi-phase-plan.md:37 | rule |
| I54 | Include explicit independent/human review gates. | archived/workflow/playbooks-v1/multi-phase-plan.md:37-38 | rule |
| I55 | Unknown tooling is a prerequisite, not a passing checkbox or universal ten-lane roster. | archived/workflow/playbooks-v1/multi-phase-plan.md:38-39 | qualifier |
| I56 | Require assembled evidence for every required target of the authorized scope before completion. | archived/workflow/playbooks-v1/multi-phase-plan.md:40 | rule |
| I57 | Deferred required targets prevent a completion verdict. | archived/workflow/playbooks-v1/multi-phase-plan.md:41 | rule |
| I58 | Failed required targets prevent a completion verdict. | archived/workflow/playbooks-v1/multi-phase-plan.md:41 | rule |
| I59 | Blocked required targets prevent a completion verdict. | archived/workflow/playbooks-v1/multi-phase-plan.md:41 | rule |
| I60 | Unexercised required targets prevent a completion verdict. | archived/workflow/playbooks-v1/multi-phase-plan.md:41 | rule |
| I61 | Assign `agent:acceptance-checker` to validate artifact syntax, references, readiness, and consistency. | archived/workflow/playbooks-v1/multi-phase-plan.md:42 | routing |
| I62 | Return defects to the owning author. | archived/workflow/playbooks-v1/multi-phase-plan.md:43 | rule |
| I63 | The coordinator sends repairs to the checker within budget. | archived/workflow/playbooks-v1/multi-phase-plan.md:43-44 | rule |
| I64 | Keep unresolved decisions and prerequisites open rather than declaring the plan executable. | archived/workflow/playbooks-v1/multi-phase-plan.md:44 | rule |
| I65 | Return the plan, ready slices, and open gates to the coordinator. | archived/workflow/playbooks-v1/multi-phase-plan.md:45 | step |
| I66 | The coordinator starts the named workflow only when execution is granted. | archived/workflow/playbooks-v1/multi-phase-plan.md:45-46 | rule |
| I67 | Planning-only work ends here. | archived/workflow/playbooks-v1/multi-phase-plan.md:46 | rule |
| I68 | The reply includes Plan/Spec/Task paths. | archived/workflow/playbooks-v1/multi-phase-plan.md:48-49 | step |
| I69 | The reply includes the phase graph. | archived/workflow/playbooks-v1/multi-phase-plan.md:48-49 | step |
| I70 | The reply includes ready slices. | archived/workflow/playbooks-v1/multi-phase-plan.md:48-49 | step |
| I71 | The reply includes gates. | archived/workflow/playbooks-v1/multi-phase-plan.md:48-49 | step |
| I72 | The reply includes chosen execution. | archived/workflow/playbooks-v1/multi-phase-plan.md:48-49 | step |
| I73 | The reply includes evidence needs. | archived/workflow/playbooks-v1/multi-phase-plan.md:48-49 | step |
| I74 | Own this slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/prototype.md:3 | routing |
| I75 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/prototype.md:3 | rule |
| I76 | Use the `coordination-policy` skill for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/prototype.md:4-5 | routing |
| I77 | Build the smallest experiment that separates alternatives. | archived/workflow/playbooks-v1/prototype.md:7-8 | rule |
| I78 | Return observations and a chosen direction. | archived/workflow/playbooks-v1/prototype.md:7-8 | step |
| I79 | Authorized production implementation follows Feature. | archived/workflow/playbooks-v1/prototype.md:9 | routing |
| I80 | Assign `agent:experiment-author` to name the uncertainty and the observation that separates alternatives. | archived/workflow/playbooks-v1/prototype.md:11-12 | routing |
| I81 | No discriminating question means no prototype. | archived/workflow/playbooks-v1/prototype.md:12 | rule |
| I82 | Reuse settled direction and existing evidence. | archived/workflow/playbooks-v1/prototype.md:12 | rule |
| I83 | Assign `agent:evidence-synthesizer` to gather references when the design space is open. | archived/workflow/playbooks-v1/prototype.md:13 | routing |
| I84 | Recommend meaningful alternatives. | archived/workflow/playbooks-v1/prototype.md:14 | step |
| I85 | Involve the user in product preferences, not factual behavior that a run can establish. | archived/workflow/playbooks-v1/prototype.md:14-15 | rule |
| I86 | Assign `agent:experiment-author` to use the `prototype` skill to build the smallest disposable experiment outside production source. | archived/workflow/playbooks-v1/prototype.md:16-17 | routing |
| I87 | For visuals, render and drive the interaction. | archived/workflow/playbooks-v1/prototype.md:17-18 | step |
| I88 | For behavior, observe the real output, timing, or state that decides the fork. | archived/workflow/playbooks-v1/prototype.md:18 | step |
| I89 | Assign `agent:experiment-author` to label visual alternatives. | archived/workflow/playbooks-v1/prototype.md:19 | routing |
| I90 | Provide a switcher when useful. | archived/workflow/playbooks-v1/prototype.md:19 | qualifier |
| I91 | Run behavioral alternatives through one repeatable recipe. | archived/workflow/playbooks-v1/prototype.md:20 | step |
| I92 | Assign `agent:evidence-synthesizer` to compare the observations under the same conditions. | archived/workflow/playbooks-v1/prototype.md:20-21 | routing |
| I93 | If independent candidates could change the choice, return that need to the coordinator for arena. | archived/workflow/playbooks-v1/prototype.md:21-22 | rule |
| I94 | Use the `arena` skill for that arena. | archived/workflow/playbooks-v1/prototype.md:22 | routing |
| I95 | Return the observations and recommendation. | archived/workflow/playbooks-v1/prototype.md:23 | step |
| I96 | Only for unresolved consequential product choices, assign `agent:planning-interviewer` planning. | archived/workflow/playbooks-v1/prototype.md:23-24 | routing |
| I97 | Use the `planning` skill for that planning. | archived/workflow/playbooks-v1/prototype.md:24 | routing |
| I98 | Return the observed tradeoffs. | archived/workflow/playbooks-v1/prototype.md:24-26 | step |
| I99 | Relay those choices through Workflow. | archived/workflow/playbooks-v1/prototype.md:26 | rule |
| I100 | Keep guesses visible. | archived/workflow/playbooks-v1/prototype.md:26 | rule |
| I101 | A settled factual result needs no new interview. | archived/workflow/playbooks-v1/prototype.md:27 | exception |
| I102 | Continue within the existing grant. | archived/workflow/playbooks-v1/prototype.md:27 | rule |
| I103 | Assign `agent:plan-writer` to to-plan for material decision changes. | archived/workflow/playbooks-v1/prototype.md:28-29 | routing |
| I104 | Use the `to-plan` skill for material decision changes. | archived/workflow/playbooks-v1/prototype.md:28-29 | routing |
| I105 | Recheck affected observations when constraints change. | archived/workflow/playbooks-v1/prototype.md:30 | rule |
| I106 | Repeat the smallest needed probe within budget. | archived/workflow/playbooks-v1/prototype.md:30-31 | rule |
| I107 | Retain failed evidence. | archived/workflow/playbooks-v1/prototype.md:31 | rule |
| I108 | Assign `agent:workflow-coordinator` to carry the chosen direction into Feature or contract design if the current grant includes building. | archived/workflow/playbooks-v1/prototype.md:32-33 | routing |
| I109 | If the current grant includes building, carry the chosen direction into Feature or contract design. | archived/workflow/playbooks-v1/prototype.md:32-33 | rule |
| I110 | If the current grant does not include building, return the scratch artifact and decision evidence. | archived/workflow/playbooks-v1/prototype.md:33-34 | rule |
| I111 | Do not ship the prototype as proof. | archived/workflow/playbooks-v1/prototype.md:34 | rule |
| I112 | The reply includes the question. | archived/workflow/playbooks-v1/prototype.md:36-37 | step |
| I113 | The reply includes alternatives. | archived/workflow/playbooks-v1/prototype.md:36-37 | step |
| I114 | The reply includes observations. | archived/workflow/playbooks-v1/prototype.md:36-37 | step |
| I115 | The reply includes the recommendation. | archived/workflow/playbooks-v1/prototype.md:36-37 | step |
| I116 | The reply includes scratch paths. | archived/workflow/playbooks-v1/prototype.md:36-37 | step |
| I117 | The reply includes unresolved choices. | archived/workflow/playbooks-v1/prototype.md:36-37 | step |