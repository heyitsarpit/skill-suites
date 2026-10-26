# Inventory: playbook-build

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Run one feature slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/feature.md:3 | definition |
| I2 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/feature.md:3 | rule |
| I3 | The coordinator owns phase progression. | archived/workflow/playbooks-v1/feature.md:3-4 | rule |
| I4 | Delegate substantive work when needed. | archived/workflow/playbooks-v1/feature.md:4 | rule |
| I5 | Read the assigned outcome, authority, budget, endpoint, and current records. | archived/workflow/playbooks-v1/feature.md:5 | step |
| I6 | Use the `coordination-policy` skill for dispatch and handoffs. | archived/workflow/playbooks-v1/feature.md:5-6 | routing |
| I7 | Use the worker brief for bounded assignments. | archived/workflow/playbooks-v1/feature.md:8 | routing |
| I8 | Give workers actual upstream results. | archived/workflow/playbooks-v1/feature.md:9 | rule |
| I9 | Give workers relevant methods for their phase. | archived/workflow/playbooks-v1/feature.md:9 | rule |
| I10 | Bind configured models. | archived/workflow/playbooks-v1/feature.md:10 | rule |
| I11 | Explicitly reuse compatible duties. | archived/workflow/playbooks-v1/feature.md:10 | rule |
| I12 | Keep checkers independent of authors. | archived/workflow/playbooks-v1/feature.md:10 | rule |
| I13 | Return each preparation phase result with a recommended next step. | archived/workflow/playbooks-v1/feature.md:14 | rule |
| I14 | After each preparation phase, stop unless an explicit combined grant covers the next phase. | archived/workflow/playbooks-v1/feature.md:14-15 | qualifier |
| I15 | Carry an explicit combined grant forward without asking again. | archived/workflow/playbooks-v1/feature.md:15 | rule |
| I16 | Treat Task refinement and readiness checks as completing Spec preparation. | archived/workflow/playbooks-v1/feature.md:16-17 | definition |
| I17 | Do not treat Task refinement and readiness checks as a separate human checkpoint. | archived/workflow/playbooks-v1/feature.md:16-17 | qualifier |
| I18 | Reuse approved Plan decisions when designing affected modules. | archived/workflow/playbooks-v1/feature.md:19-20 | step |
| I19 | For unsettled intent, use the `planning` and `to-plan` skills to settle outcomes and Plan Verification targets. | archived/workflow/playbooks-v1/feature.md:19-20 | routing |
| I20 | Return the Plan for approval before dependent work. | archived/workflow/playbooks-v1/feature.md:21 | step |
| I21 | Reuse approval of unchanged content. | archived/workflow/playbooks-v1/feature.md:21 | rule |
| I22 | Run Module design to establish normative Requirements, behavioral Invariants, and test obligations. | archived/workflow/playbooks-v1/feature.md:22-23 | routing |
| I23 | Use implementation exploration to challenge feasibility and missing decisions. | archived/workflow/playbooks-v1/feature.md:23 | rule |
| I24 | Treat private design properties as optional notes unless they are agreed constraints. | archived/workflow/playbooks-v1/feature.md:24 | qualifier |
| I25 | Reuse adequate contracts and design. | archived/workflow/playbooks-v1/feature.md:25 | rule |
| I26 | Investigate unresolved boundaries with the `change-impact` skill. | archived/workflow/playbooks-v1/feature.md:25-26 | routing |
| I27 | Return cohesive Spec snapshots. | archived/workflow/playbooks-v1/feature.md:26 | rule |
| I28 | Return review verdicts. | archived/workflow/playbooks-v1/feature.md:26 | rule |
| I29 | Return open gates. | archived/workflow/playbooks-v1/feature.md:26 | rule |
| I30 | Preserve any agreed Spec approval gate. | archived/workflow/playbooks-v1/feature.md:27 | rule |
| I31 | Planning-only work ends at the requested artifacts. | archived/workflow/playbooks-v1/feature.md:27 | qualifier |
| I32 | Use the `to-task` skill with the Plan and module designs to create and reconcile Tasks. | archived/workflow/playbooks-v1/feature.md:29 | routing |
| I33 | Require bounded complete paths. | archived/workflow/playbooks-v1/feature.md:30 | rule |
| I34 | Require write scopes. | archived/workflow/playbooks-v1/feature.md:30 | rule |
| I35 | Require executable checks. | archived/workflow/playbooks-v1/feature.md:30 | rule |
| I36 | Require genuine dependencies. | archived/workflow/playbooks-v1/feature.md:30 | rule |
| I37 | Identify shared prerequisites. | archived/workflow/playbooks-v1/feature.md:31 | step |
| I38 | Identify conflicting write scopes. | archived/workflow/playbooks-v1/feature.md:31 | step |
| I39 | Reuse and refine existing Tasks. | archived/workflow/playbooks-v1/feature.md:31 | rule |
| I40 | Assign work for required verification. | archived/workflow/playbooks-v1/feature.md:32 | rule |
| I41 | Assign work for unresolved implementation prerequisites. | archived/workflow/playbooks-v1/feature.md:32 | rule |
| I42 | Assign work for unresolved tooling prerequisites. | archived/workflow/playbooks-v1/feature.md:32 | rule |
| I43 | Keep blocked work draft. | archived/workflow/playbooks-v1/feature.md:33 | rule |
| I44 | Independent ready slices can proceed within authorization. | archived/workflow/playbooks-v1/feature.md:33 | qualifier |
| I45 | Return Task paths. | archived/workflow/playbooks-v1/feature.md:34 | rule |
| I46 | Return readiness. | archived/workflow/playbooks-v1/feature.md:34 | rule |
| I47 | Return blockers. | archived/workflow/playbooks-v1/feature.md:34 | rule |
| I48 | Return expected evidence. | archived/workflow/playbooks-v1/feature.md:34 | rule |
| I49 | Check Tasks against the settled Specs and Plan Verification targets. | archived/workflow/playbooks-v1/feature.md:36 | step |
| I50 | Resolve missing contracts through Module design. | archived/workflow/playbooks-v1/feature.md:37 | rule |
| I51 | Resolve missing design through Module design. | archived/workflow/playbooks-v1/feature.md:37 | rule |
| I52 | Refine affected Tasks after changes. | archived/workflow/playbooks-v1/feature.md:37 | rule |
| I53 | Require applicable contract gates before execution. | archived/workflow/playbooks-v1/feature.md:38 | rule |
| I54 | Require applicable tooling gates before execution. | archived/workflow/playbooks-v1/feature.md:38 | rule |
| I55 | Require applicable approval gates before execution. | archived/workflow/playbooks-v1/feature.md:38 | rule |
| I56 | Valid artifacts are not passing product evidence. | archived/workflow/playbooks-v1/feature.md:38-39 | qualifier |
| I57 | A plausible design is not passing product evidence. | archived/workflow/playbooks-v1/feature.md:39 | qualifier |
| I58 | Return ready work and remaining gates. | archived/workflow/playbooks-v1/feature.md:39 | rule |
| I59 | Within the authorized Task set and limits, continue through implementation, checks, required review, repair, integration, verification, and record updates. | archived/workflow/playbooks-v1/feature.md:41-42 | qualifier |
| I60 | Require a ready owning Task before code changes. | archived/workflow/playbooks-v1/feature.md:43 | rule |
| I61 | Keep coupled work with one worker. | archived/workflow/playbooks-v1/feature.md:44 | rule |
| I62 | Fan out independent ready slices. | archived/workflow/playbooks-v1/feature.md:44 | rule |
| I63 | Reuse current complete-path evidence. | archived/workflow/playbooks-v1/feature.md:45 | rule |
| I64 | Otherwise require a checked narrow consumer path before broad implementation. | archived/workflow/playbooks-v1/feature.md:45-46 | qualifier |
| I65 | Use the `execute-task` skill to coordinate the loop. | archived/workflow/playbooks-v1/feature.md:46 | routing |
| I66 | Give `agent:implementer` its method. | archived/workflow/playbooks-v1/feature.md:47-48 | routing |
| I67 | Give `agent:implementer` the Task. | archived/workflow/playbooks-v1/feature.md:47 | rule |
| I68 | Give `agent:implementer` the contracts. | archived/workflow/playbooks-v1/feature.md:48 | rule |
| I69 | Give `agent:implementer` the base/dirty state. | archived/workflow/playbooks-v1/feature.md:48 | rule |
| I70 | Give `agent:implementer` the write scope. | archived/workflow/playbooks-v1/feature.md:48 | rule |
| I71 | Give `agent:implementer` the lint reference. | archived/workflow/playbooks-v1/feature.md:48-49 | routing |
| I72 | Require repeatable public-boundary tests. | archived/workflow/playbooks-v1/feature.md:49-50 | rule |
| I73 | Missing tests are implementation work. | archived/workflow/playbooks-v1/feature.md:49-50 | definition |
| I74 | Give `agent:acceptance-checker` its method. | archived/workflow/playbooks-v1/feature.md:51 | routing |
| I75 | Give `agent:acceptance-checker` the actual patch and evidence. | archived/workflow/playbooks-v1/feature.md:51-52 | rule |
| I76 | Return product failures to the implementer. | archived/workflow/playbooks-v1/feature.md:53 | rule |
| I77 | Return contract gaps to phase 1. | archived/workflow/playbooks-v1/feature.md:53 | rule |
| I78 | Return design gaps to phase 1. | archived/workflow/playbooks-v1/feature.md:53 | rule |
| I79 | Repeat affected checks after repairs. | archived/workflow/playbooks-v1/feature.md:54 | rule |
| I80 | Release dependent Tasks only on current passing gates. | archived/workflow/playbooks-v1/feature.md:54 | qualifier |
| I81 | Return the checked patch. | archived/workflow/playbooks-v1/feature.md:55 | rule |
| I82 | Return the snapshot. | archived/workflow/playbooks-v1/feature.md:55 | rule |
| I83 | Return verdicts. | archived/workflow/playbooks-v1/feature.md:55 | rule |
| I84 | Return evidence. | archived/workflow/playbooks-v1/feature.md:55 | rule |
| I85 | Assign `agent:integrator` shared assembly only when needed. | archived/workflow/playbooks-v1/feature.md:57 | qualifier |
| I86 | Assign `agent:runtime-operator` runtime verification for missing complete-path evidence. | archived/workflow/playbooks-v1/feature.md:58-59 | qualifier |
| I87 | Give the acceptance checker the assembled snapshot. | archived/workflow/playbooks-v1/feature.md:59 | rule |
| I88 | Have the acceptance checker assess the complete result. | archived/workflow/playbooks-v1/feature.md:60 | rule |
| I89 | Have the acceptance checker rerun affected checks from phase 4. | archived/workflow/playbooks-v1/feature.md:60 | rule |
| I90 | Cover every required target of the authorized scope at the assembled snapshot. | archived/workflow/playbooks-v1/feature.md:61 | rule |
| I91 | Deferred required targets prevent a completion verdict. | archived/workflow/playbooks-v1/feature.md:62 | qualifier |
| I92 | Failed required targets prevent a completion verdict. | archived/workflow/playbooks-v1/feature.md:62 | qualifier |
| I93 | Blocked required targets prevent a completion verdict. | archived/workflow/playbooks-v1/feature.md:62 | qualifier |
| I94 | Unexercised required targets prevent a completion verdict. | archived/workflow/playbooks-v1/feature.md:62 | qualifier |
| I95 | Have the checker return missing required independent review to the coordinator. | archived/workflow/playbooks-v1/feature.md:63-64 | rule |
| I96 | Use the `review` skill for required review. | archived/workflow/playbooks-v1/feature.md:63-64 | routing |
| I97 | Give reviewers their assigned methods. | archived/workflow/playbooks-v1/feature.md:64 | rule |
| I98 | Return product findings to phase 4. | archived/workflow/playbooks-v1/feature.md:65 | rule |
| I99 | Return contract gaps to phase 1. | archived/workflow/playbooks-v1/feature.md:65 | rule |
| I100 | Return design gaps to phase 1. | archived/workflow/playbooks-v1/feature.md:65 | rule |
| I101 | Give `agent:record-writer` final verdicts. | archived/workflow/playbooks-v1/feature.md:68-69 | rule |
| I102 | Give `agent:record-writer` workflow-cli. | archived/workflow/playbooks-v1/feature.md:68-69 | routing |
| I103 | Mark Tasks done only after required gates pass at the final snapshot. | archived/workflow/playbooks-v1/feature.md:69-70 | qualifier |
| I104 | For granted publication, give `agent:delivery-operator` applicable Opening a PR steps. | archived/workflow/playbooks-v1/feature.md:71-72 | qualifier |
| I105 | Preserve any granted remaining delivery lifecycle. | archived/workflow/playbooks-v1/feature.md:72 | rule |
| I106 | Stop at the endpoint, budget, or explicit hold. | archived/workflow/playbooks-v1/feature.md:74 | rule |
| I107 | If no authorized work is ready, return blockers. | archived/workflow/playbooks-v1/feature.md:74-75 | qualifier |
| I108 | If no authorized work is ready, return the owning phase. | archived/workflow/playbooks-v1/feature.md:75 | qualifier |
| I109 | Relay product questions through Workflow. | archived/workflow/playbooks-v1/feature.md:75 | rule |
| I110 | Workers repair technical findings. | archived/workflow/playbooks-v1/feature.md:75 | rule |
| I111 | On hold, stop new dispatch. | archived/workflow/playbooks-v1/feature.md:76 | qualifier |
| I112 | On hold, stop owned workers. | archived/workflow/playbooks-v1/feature.md:76 | qualifier |
| I113 | On hold, return worker state with a recoverable checkpoint. | archived/workflow/playbooks-v1/feature.md:76-77 | qualifier |
| I114 | Reply to Workflow with the consumer outcome. | archived/workflow/playbooks-v1/feature.md:79-80 | rule |
| I115 | Reply to Workflow with the chosen shape and reason. | archived/workflow/playbooks-v1/feature.md:79-80 | rule |
| I116 | Reply to Workflow with Plan/Spec/Task paths. | archived/workflow/playbooks-v1/feature.md:79-80 | rule |
| I117 | Reply to Workflow with the snapshot. | archived/workflow/playbooks-v1/feature.md:79-80 | rule |
| I118 | Reply to Workflow with verdicts. | archived/workflow/playbooks-v1/feature.md:80 | rule |
| I119 | Reply to Workflow with evidence. | archived/workflow/playbooks-v1/feature.md:80 | rule |
| I120 | Reply to Workflow with open gates. | archived/workflow/playbooks-v1/feature.md:80 | rule |
| I121 | Reply to Workflow with the next authorized boundary. | archived/workflow/playbooks-v1/feature.md:80 | rule |
| I122 | Run the refactoring slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/refactoring.md:3 | definition |
| I123 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/refactoring.md:3 | rule |
| I124 | Use `coordination-policy` for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/refactoring.md:3-5 | routing |
| I125 | Capture current behavior. | archived/workflow/playbooks-v1/refactoring.md:7 | step |
| I126 | Settle changed boundaries. | archived/workflow/playbooks-v1/refactoring.md:7 | step |
| I127 | Refactor after capturing behavior and settling changed boundaries. | archived/workflow/playbooks-v1/refactoring.md:7 | step |
| I128 | Prove behavioral equivalence after refactoring. | archived/workflow/playbooks-v1/refactoring.md:7 | step |
| I129 | Keep unrelated feature requests in separate scope. | archived/workflow/playbooks-v1/refactoring.md:8 | rule |
| I130 | Keep unrelated bugs in separate scope. | archived/workflow/playbooks-v1/refactoring.md:8 | rule |
| I131 | For missing caller/behavior facts, use runtime exploration. | archived/workflow/playbooks-v1/refactoring.md:10-11 | qualifier |
| I132 | Reuse valid findings. | archived/workflow/playbooks-v1/refactoring.md:11 | rule |
| I133 | Pin outputs with an existing public-boundary check, capture, or equivalence harness. | archived/workflow/playbooks-v1/refactoring.md:11-13 | rule |
| I134 | Pin failures with an existing public-boundary check, capture, or equivalence harness. | archived/workflow/playbooks-v1/refactoring.md:11-13 | rule |
| I135 | Pin ordering with an existing public-boundary check, capture, or equivalence harness. | archived/workflow/playbooks-v1/refactoring.md:11-13 | rule |
| I136 | Pin side effects with an existing public-boundary check, capture, or equivalence harness. | archived/workflow/playbooks-v1/refactoring.md:11-13 | rule |
| I137 | Compilation alone is not a behavioral pin. | archived/workflow/playbooks-v1/refactoring.md:13-14 | qualifier |
| I138 | Name the structural burden. | archived/workflow/playbooks-v1/refactoring.md:15 | step |
| I139 | Name the target shape. | archived/workflow/playbooks-v1/refactoring.md:15 | step |
| I140 | Apply code composition to boundaries and interface depth. | archived/workflow/playbooks-v1/refactoring.md:15-16 | routing |
| I141 | Delete redundant paths before adding abstractions. | archived/workflow/playbooks-v1/refactoring.md:17-18 | rule |
| I142 | A new layer must remove a real burden. | archived/workflow/playbooks-v1/refactoring.md:18 | rule |
| I143 | Return consequential contract implications to the coordinator. | archived/workflow/playbooks-v1/refactoring.md:19-20 | rule |
| I144 | Request Arena for unsettled shapes. | archived/workflow/playbooks-v1/refactoring.md:20 | qualifier |
| I145 | Request bounded run design for large migrations. | archived/workflow/playbooks-v1/refactoring.md:20 | qualifier |
| I146 | Reuse settled design. | archived/workflow/playbooks-v1/refactoring.md:20-21 | rule |
| I147 | Assign `agent:task-designer` to draft or reuse Tasks before contract work. | archived/workflow/playbooks-v1/refactoring.md:22-23 | step |
| I148 | Resolve consequential implications through to-spec. | archived/workflow/playbooks-v1/refactoring.md:23-24 | routing |
| I149 | Have `agent:spec-author` use author guidance. | archived/workflow/playbooks-v1/refactoring.md:24-25 | routing |
| I150 | Refine affected Tasks against settled contracts. | archived/workflow/playbooks-v1/refactoring.md:25-26 | rule |
| I151 | Require readiness before code changes. | archived/workflow/playbooks-v1/refactoring.md:26 | rule |
| I152 | Assign bounded moves through execute-task. | archived/workflow/playbooks-v1/refactoring.md:27-28 | routing |
| I153 | Give `agent:implementer` its method. | archived/workflow/playbooks-v1/refactoring.md:28-29 | routing |
| I154 | The implementer keeps the behavior pin green. | archived/workflow/playbooks-v1/refactoring.md:29 | rule |
| I155 | The implementer inventories callers for renamed APIs. | archived/workflow/playbooks-v1/refactoring.md:29-30 | rule |
| I156 | The implementer inventories strings for renamed APIs. | archived/workflow/playbooks-v1/refactoring.md:30 | rule |
| I157 | The implementer inventories docs for renamed APIs. | archived/workflow/playbooks-v1/refactoring.md:30 | rule |
| I158 | The implementer inventories back-references for renamed APIs. | archived/workflow/playbooks-v1/refactoring.md:30 | rule |
| I159 | Migrate all in-scope consumers before removing an internal API. | archived/workflow/playbooks-v1/refactoring.md:31-32 | qualifier |
| I160 | Preserve external compatibility commitments. | archived/workflow/playbooks-v1/refactoring.md:32 | rule |
| I161 | Declare permitted intermediate failures. | archived/workflow/playbooks-v1/refactoring.md:32-33 | rule |
| I162 | Require final checks at the boundary. | archived/workflow/playbooks-v1/refactoring.md:33 | rule |
| I163 | Apply Task acceptance checking. | archived/workflow/playbooks-v1/refactoring.md:34-35 | routing |
| I164 | Compare baseline and final behavior. | archived/workflow/playbooks-v1/refactoring.md:35 | step |
| I165 | Request independent review through the coordinator when required. | archived/workflow/playbooks-v1/refactoring.md:35-37 | qualifier |
| I166 | Return unjustified complexity to the implementer for removal and rechecking. | archived/workflow/playbooks-v1/refactoring.md:37-38 | rule |
| I167 | Route changed guarantees to step 3. | archived/workflow/playbooks-v1/refactoring.md:38 | rule |
| I168 | Recheck the assembled final snapshot against the behavior pin. | archived/workflow/playbooks-v1/refactoring.md:38-39 | rule |
| I169 | Preserve failures in the Task. | archived/workflow/playbooks-v1/refactoring.md:39 | rule |
| I170 | Preserve unrun scope in the Task. | archived/workflow/playbooks-v1/refactoring.md:39 | rule |
| I171 | `agent:record-writer` preserves Task evidence. | archived/workflow/playbooks-v1/refactoring.md:40 | rule |
| I172 | `agent:delivery-operator` shapes authorized commits into verifiable units. | archived/workflow/playbooks-v1/refactoring.md:40-41 | rule |
| I173 | Give the delivery operator applicable Opening a PR steps only within the delivery grant. | archived/workflow/playbooks-v1/refactoring.md:41-42 | qualifier |
| I174 | Mark Tasks done only after their required final-snapshot gates pass. | archived/workflow/playbooks-v1/refactoring.md:42 | qualifier |
| I175 | Reply with the structural change. | archived/workflow/playbooks-v1/refactoring.md:44-45 | rule |
| I176 | Reply with the pinned contract. | archived/workflow/playbooks-v1/refactoring.md:44-45 | rule |
| I177 | Reply with equivalence evidence. | archived/workflow/playbooks-v1/refactoring.md:44-45 | rule |
| I178 | Reply with the burden removed. | archived/workflow/playbooks-v1/refactoring.md:45 | rule |
| I179 | Reply with remaining work. | archived/workflow/playbooks-v1/refactoring.md:45 | rule |
| I180 | Run the visual parity slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/visual-parity.md:3 | definition |
| I181 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/visual-parity.md:3 | rule |
| I182 | Use `coordination-policy` for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/visual-parity.md:3-5 | routing |
| I183 | Fix the visual baseline. | archived/workflow/playbooks-v1/visual-parity.md:7 | step |
| I184 | Compare matching states. | archived/workflow/playbooks-v1/visual-parity.md:7 | step |
| I185 | Repair differences. | archived/workflow/playbooks-v1/visual-parity.md:7 | step |
| I186 | Recheck the actual surface. | archived/workflow/playbooks-v1/visual-parity.md:7-8 | step |
| I187 | A missing baseline blocks the parity claim. | archived/workflow/playbooks-v1/visual-parity.md:9 | qualifier |
| I188 | Read the agreed source appearance, components, and states. | archived/workflow/playbooks-v1/visual-parity.md:11-12 | step |
| I189 | Fix the viewport. | archived/workflow/playbooks-v1/visual-parity.md:12 | step |
| I190 | Fix the fonts. | archived/workflow/playbooks-v1/visual-parity.md:12 | step |
| I191 | Fix the theme. | archived/workflow/playbooks-v1/visual-parity.md:12 | step |
| I192 | Fix the scale. | archived/workflow/playbooks-v1/visual-parity.md:12 | step |
| I193 | Fix the seed data. | archived/workflow/playbooks-v1/visual-parity.md:12 | step |
| I194 | Fix the animations. | archived/workflow/playbooks-v1/visual-parity.md:12 | step |
| I195 | Fix the capture conditions. | archived/workflow/playbooks-v1/visual-parity.md:12 | step |
| I196 | Define masks before migration. | archived/workflow/playbooks-v1/visual-parity.md:12-13 | qualifier |
| I197 | Define tolerance before migration. | archived/workflow/playbooks-v1/visual-parity.md:13 | qualifier |
| I198 | Pixel-exact parity uses zero differences outside agreed masks. | archived/workflow/playbooks-v1/visual-parity.md:13 | definition |
| I199 | Before harness changes or migration, assign `agent:task-designer` to-task for a ready owning Task. | archived/workflow/playbooks-v1/visual-parity.md:14-16 | qualifier |
| I200 | Assessment alone needs no new Task. | archived/workflow/playbooks-v1/visual-parity.md:15-16 | exception |
| I201 | Establish a working capture/diff harness on the baseline. | archived/workflow/playbooks-v1/visual-parity.md:17-18 | step |
| I202 | Reuse the project's harness. | archived/workflow/playbooks-v1/visual-parity.md:18 | rule |
| I203 | Build the smallest missing lever. | archived/workflow/playbooks-v1/visual-parity.md:18 | rule |
| I204 | Do not edit baselines merely to make a patch pass. | archived/workflow/playbooks-v1/visual-parity.md:18-19 | rule |
| I205 | Do not edit masks merely to make a patch pass. | archived/workflow/playbooks-v1/visual-parity.md:19 | rule |
| I206 | Do not edit tolerance merely to make a patch pass. | archived/workflow/playbooks-v1/visual-parity.md:19 | rule |
| I207 | For a migration, assign shared primitives first. | archived/workflow/playbooks-v1/visual-parity.md:20-21 | qualifier |
| I208 | Give `agent:implementer` isolated write scopes or worktrees. | archived/workflow/playbooks-v1/visual-parity.md:21 | rule |
| I209 | Give `agent:implementer` exact states and capture gates. | archived/workflow/playbooks-v1/visual-parity.md:21-22 | rule |
| I210 | Use execute-task for migration work. | archived/workflow/playbooks-v1/visual-parity.md:22 | routing |
| I211 | Give the implementer its method. | archived/workflow/playbooks-v1/visual-parity.md:22-23 | routing |
| I212 | Keep behavioral changes outside the visual migration. | archived/workflow/playbooks-v1/visual-parity.md:23-24 | rule |
| I213 | For assessment alone, capture the existing target. | archived/workflow/playbooks-v1/visual-parity.md:24-25 | qualifier |
| I214 | For assessment alone, do not assign repairs. | archived/workflow/playbooks-v1/visual-parity.md:24-25 | exception |
| I215 | Drive each state through runtime verification. | archived/workflow/playbooks-v1/visual-parity.md:26-27 | step |
| I216 | Compare matched captures by image diff. | archived/workflow/playbooks-v1/visual-parity.md:27-28 | step |
| I217 | Inspect deltas. | archived/workflow/playbooks-v1/visual-parity.md:28 | step |
| I218 | Return failures to the coordinator for authorized repair. | archived/workflow/playbooks-v1/visual-parity.md:28 | rule |
| I219 | A screenshot does not prove pixel equivalence. | archived/workflow/playbooks-v1/visual-parity.md:28-30 | qualifier |
| I220 | `agent:integrator` assembles shared changes. | archived/workflow/playbooks-v1/visual-parity.md:31 | rule |
| I221 | `agent:acceptance-checker` checks assembled screens. | archived/workflow/playbooks-v1/visual-parity.md:31-32 | rule |
| I222 | Intentional appearance changes need their stated acceptance. | archived/workflow/playbooks-v1/visual-parity.md:32 | qualifier |
| I223 | Intentional appearance changes need a reviewed baseline update. | archived/workflow/playbooks-v1/visual-parity.md:32 | qualifier |
| I224 | Unresolved conditions remain blocked. | archived/workflow/playbooks-v1/visual-parity.md:32-33 | rule |
| I225 | Route product failures to the implementer. | archived/workflow/playbooks-v1/visual-parity.md:33-34 | rule |
| I226 | Route capture defects to the experiment author only within repair authority. | archived/workflow/playbooks-v1/visual-parity.md:33-34 | qualifier |
| I227 | Assessment-only work returns findings. | archived/workflow/playbooks-v1/visual-parity.md:34-35 | qualifier |
| I228 | Recheck affected states on the assembled revision. | archived/workflow/playbooks-v1/visual-parity.md:35 | rule |
| I229 | Preserve masks throughout repairs. | archived/workflow/playbooks-v1/visual-parity.md:35-36 | rule |
| I230 | Preserve tolerance throughout repairs. | archived/workflow/playbooks-v1/visual-parity.md:36 | rule |
| I231 | Preserve the agreed baseline throughout repairs. | archived/workflow/playbooks-v1/visual-parity.md:36 | rule |
| I232 | Preserve captures in the established evidence location. | archived/workflow/playbooks-v1/visual-parity.md:37-38 | rule |
| I233 | Preserve diffs in the established evidence location. | archived/workflow/playbooks-v1/visual-parity.md:37-38 | rule |
| I234 | Record failed states. | archived/workflow/playbooks-v1/visual-parity.md:38 | rule |
| I235 | Record blocked states. | archived/workflow/playbooks-v1/visual-parity.md:38 | rule |
| I236 | Mark the Task done only after its required final gates. | archived/workflow/playbooks-v1/visual-parity.md:38 | qualifier |
| I237 | `agent:resource-operator` cleans up after evidence is retained. | archived/workflow/playbooks-v1/visual-parity.md:39 | qualifier |
| I238 | Assign required review from the contract and assignment. | archived/workflow/playbooks-v1/visual-parity.md:40-41 | rule |
| I239 | Give `agent:delivery-operator` applicable Opening a PR steps only within the delivery grant. | archived/workflow/playbooks-v1/visual-parity.md:41-42 | qualifier |
| I240 | Reply with states/components. | archived/workflow/playbooks-v1/visual-parity.md:44 | rule |
| I241 | Reply with measured differences. | archived/workflow/playbooks-v1/visual-parity.md:44 | rule |
| I242 | Reply with baseline and capture conditions. | archived/workflow/playbooks-v1/visual-parity.md:44 | rule |
| I243 | Reply with remaining gaps. | archived/workflow/playbooks-v1/visual-parity.md:44 | rule |
| I244 | Own the orchestrate slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/orchestrate.md:3 | definition |
| I245 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/orchestrate.md:3 | rule |
| I246 | Use `coordination-policy` for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/orchestrate.md:3-5 | routing |
| I247 | Use Orchestrate when work outlives one bounded owner. | archived/workflow/playbooks-v1/orchestrate.md:7 | qualifier |
| I248 | One-session work can use Autonomous run. | archived/workflow/playbooks-v1/orchestrate.md:7-8 | exception |
| I249 | Frame the counted outcome. | archived/workflow/playbooks-v1/orchestrate.md:10 | step |
| I250 | Frame the units. | archived/workflow/playbooks-v1/orchestrate.md:10 | step |
| I251 | Frame tracks if needed. | archived/workflow/playbooks-v1/orchestrate.md:10 | qualifier |
| I252 | Frame effort. | archived/workflow/playbooks-v1/orchestrate.md:10 | step |
| I253 | Frame budget. | archived/workflow/playbooks-v1/orchestrate.md:10 | step |
| I254 | Frame the delivery ceiling. | archived/workflow/playbooks-v1/orchestrate.md:10-11 | step |
| I255 | Frame reserved human gates. | archived/workflow/playbooks-v1/orchestrate.md:11 | step |
| I256 | Read current commitments. | archived/workflow/playbooks-v1/orchestrate.md:11 | step |
| I257 | Read actual project state. | archived/workflow/playbooks-v1/orchestrate.md:11 | step |
| I258 | Use Multi-phase plan when the executable decomposition is missing. | archived/workflow/playbooks-v1/orchestrate.md:12 | qualifier |
| I259 | Derive active roles from the program. | archived/workflow/playbooks-v1/orchestrate.md:13 | step |
| I260 | Use setup's model preferences. | archived/workflow/playbooks-v1/orchestrate.md:13-14 | rule |
| I261 | Keep assignments explicit. | archived/workflow/playbooks-v1/orchestrate.md:15 | rule |
| I262 | Use graph design when complexity warrants it. | archived/workflow/playbooks-v1/orchestrate.md:15-16 | qualifier |
| I263 | Add a track coordinator only when its coordination load needs one. | archived/workflow/playbooks-v1/orchestrate.md:16-17 | qualifier |
| I264 | Use the `orchestrate` skill for isolation, standalone briefs, dispatch, liveness, replacements, and integration. | archived/workflow/playbooks-v1/orchestrate.md:18-19 | routing |
| I265 | The `orchestrate` skill owns those mechanics. | archived/workflow/playbooks-v1/orchestrate.md:19 | definition |
| I266 | This playbook owns program flow. | archived/workflow/playbooks-v1/orchestrate.md:19-20 | definition |
| I267 | Keep the same owner for this method. | archived/workflow/playbooks-v1/orchestrate.md:20 | rule |
| I268 | Give workers bounded phase methods. | archived/workflow/playbooks-v1/orchestrate.md:20-21 | rule |
| I269 | Give workers actual upstream findings. | archived/workflow/playbooks-v1/orchestrate.md:21 | rule |
| I270 | Do not give workers this composite method. | archived/workflow/playbooks-v1/orchestrate.md:21-22 | rule |
| I271 | Do not give workers just a dependency label. | archived/workflow/playbooks-v1/orchestrate.md:21-22 | rule |
| I272 | Run one representative unit through build, checking, review, and its delivery boundary. | archived/workflow/playbooks-v1/orchestrate.md:23-24 | step |
| I273 | If the pilot exposes a broken brief, assign its owner to correct it before scaling. | archived/workflow/playbooks-v1/orchestrate.md:24-25 | qualifier |
| I274 | If the pilot exposes a broken verification recipe, assign its owner to correct it before scaling. | archived/workflow/playbooks-v1/orchestrate.md:24-25 | qualifier |
| I275 | If the pilot exposes a broken unit scope, assign its owner to correct it before scaling. | archived/workflow/playbooks-v1/orchestrate.md:24-25 | qualifier |
| I276 | Have the checker rerun affected gates before scaling after a pilot correction. | archived/workflow/playbooks-v1/orchestrate.md:25 | qualifier |
| I277 | For cheap equivalent units, use the first normally checked unit as the pilot. | archived/workflow/playbooks-v1/orchestrate.md:26-27 | qualifier |
| I278 | Refill ready work as prerequisites complete within the global limit. | archived/workflow/playbooks-v1/orchestrate.md:28-29 | rule |
| I279 | Treat completions as queue events. | archived/workflow/playbooks-v1/orchestrate.md:29 | rule |
| I280 | Wait for the integrator's atomic shared writes before processing new arrivals. | archived/workflow/playbooks-v1/orchestrate.md:29-30 | qualifier |
| I281 | Missing results remain gaps. | archived/workflow/playbooks-v1/orchestrate.md:30 | rule |
| I282 | Assemble verified units continuously within authority. | archived/workflow/playbooks-v1/orchestrate.md:31-32 | qualifier |
| I283 | Control shared writes. | archived/workflow/playbooks-v1/orchestrate.md:32 | rule |
| I284 | Have the acceptance checker recheck assembled behavior. | archived/workflow/playbooks-v1/orchestrate.md:32 | rule |
| I285 | Keep a dependency frontier green rather than spending work above it. | archived/workflow/playbooks-v1/orchestrate.md:32-33 | rule |
| I286 | Resolve failures from evidence. | archived/workflow/playbooks-v1/orchestrate.md:34-35 | rule |
| I287 | Shrink failed scope. | archived/workflow/playbooks-v1/orchestrate.md:35 | step |
| I288 | Fix capability. | archived/workflow/playbooks-v1/orchestrate.md:35 | step |
| I289 | Replace isolated stalled writers. | archived/workflow/playbooks-v1/orchestrate.md:35-36 | step |
| I290 | Reconcile late artifacts against the current base. | archived/workflow/playbooks-v1/orchestrate.md:35-36 | rule |
| I291 | Stop repeated failed assumptions. | archived/workflow/playbooks-v1/orchestrate.md:36 | rule |
| I292 | Keep Tasks and receipts resumable. | archived/workflow/playbooks-v1/orchestrate.md:37-38 | rule |
| I293 | Use Autonomous run for supported waits. | archived/workflow/playbooks-v1/orchestrate.md:38-39 | qualifier |
| I294 | One coordinator and one wake mechanism own the program. | archived/workflow/playbooks-v1/orchestrate.md:38-39 | rule |
| I295 | Continue unaffected work around human gates. | archived/workflow/playbooks-v1/orchestrate.md:39-40 | rule |
| I296 | Close only after every attempt is complete, failed, cancelled, or explicitly handed off. | archived/workflow/playbooks-v1/orchestrate.md:41-42 | qualifier |
| I297 | Close only when the real assembled outcome satisfies its predicate. | archived/workflow/playbooks-v1/orchestrate.md:42 | qualifier |
| I298 | Stop owned workers and wakeups at close. | archived/workflow/playbooks-v1/orchestrate.md:42-43 | rule |
| I299 | Retain the audit trail. | archived/workflow/playbooks-v1/orchestrate.md:43 | rule |
| I300 | Reply with predicate/counts. | archived/workflow/playbooks-v1/orchestrate.md:45 | rule |
| I301 | Reply with integrated units. | archived/workflow/playbooks-v1/orchestrate.md:45 | rule |
| I302 | Reply with frontier/revisions. | archived/workflow/playbooks-v1/orchestrate.md:45 | rule |
| I303 | Reply with verdicts. | archived/workflow/playbooks-v1/orchestrate.md:45 | rule |
| I304 | Reply with abandoned work. | archived/workflow/playbooks-v1/orchestrate.md:45 | rule |
| I305 | Reply with reserved gates. | archived/workflow/playbooks-v1/orchestrate.md:45 | rule |
| I306 | Own the autonomous run as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/autonomous-run.md:3 | definition |
| I307 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/autonomous-run.md:3 | rule |
| I308 | Use `coordination-policy` for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/autonomous-run.md:3-5 | routing |
| I309 | Use Autonomous run for one target. | archived/workflow/playbooks-v1/autonomous-run.md:7 | qualifier |
| I310 | The one-target case includes “run until done.” | archived/workflow/playbooks-v1/autonomous-run.md:7-8 | example |
| I311 | The one-target case includes “keep working.” | archived/workflow/playbooks-v1/autonomous-run.md:7-8 | example |
| I312 | The one-target case includes a user returning to review later. | archived/workflow/playbooks-v1/autonomous-run.md:7-8 | example |
| I313 | Read the conversation. | archived/workflow/playbooks-v1/autonomous-run.md:10 | step |
| I314 | Read the settled Plan/Spec/Task. | archived/workflow/playbooks-v1/autonomous-run.md:10-11 | step |
| I315 | Read allowed actions. | archived/workflow/playbooks-v1/autonomous-run.md:11 | step |
| I316 | Read the budget. | archived/workflow/playbooks-v1/autonomous-run.md:11 | step |
| I317 | Read the stop signal. | archived/workflow/playbooks-v1/autonomous-run.md:11 | step |
| I318 | State a checkable predicate. | archived/workflow/playbooks-v1/autonomous-run.md:11 | step |
| I319 | Reuse aligned intent. | archived/workflow/playbooks-v1/autonomous-run.md:11-12 | rule |
| I320 | Ask only for unresolved reserved choices. | archived/workflow/playbooks-v1/autonomous-run.md:12 | qualifier |
| I321 | Select the task's actual playbook. | archived/workflow/playbooks-v1/autonomous-run.md:13 | step |
| I322 | Select conditional phases. | archived/workflow/playbooks-v1/autonomous-run.md:13 | step |
| I323 | Run the selected playbook's phases as the same owner. | archived/workflow/playbooks-v1/autonomous-run.md:13-14 | rule |
| I324 | Give workers only bounded phase methods. | archived/workflow/playbooks-v1/autonomous-run.md:14 | rule |
| I325 | Before implementation, require a ready owning Task through the selected playbook. | archived/workflow/playbooks-v1/autonomous-run.md:14-15 | qualifier |
| I326 | No manager is needed per attempt. | archived/workflow/playbooks-v1/autonomous-run.md:15 | exception |
| I327 | Foreground execution needs no scheduler. | archived/workflow/playbooks-v1/autonomous-run.md:16 | exception |
| I328 | For event waits or cross-session execution, obtain supported wake/restart capability from setup before promising it. | archived/workflow/playbooks-v1/autonomous-run.md:16-17 | qualifier |
| I329 | Dispatch one bounded attempt. | archived/workflow/playbooks-v1/autonomous-run.md:18 | step |
| I330 | Obtain its checker verdict. | archived/workflow/playbooks-v1/autonomous-run.md:18 | step |
| I331 | Keep accepted progress. | archived/workflow/playbooks-v1/autonomous-run.md:19 | rule |
| I332 | Route failures before choosing the next attempt. | archived/workflow/playbooks-v1/autonomous-run.md:19 | rule |
| I333 | `agent:implementer` preserves rejected evidence. | archived/workflow/playbooks-v1/autonomous-run.md:20 | rule |
| I334 | `agent:implementer` restores only its attempt. | archived/workflow/playbooks-v1/autonomous-run.md:20 | rule |
| I335 | Never stack untested fixes. | archived/workflow/playbooks-v1/autonomous-run.md:21 | rule |
| I336 | Never weaken the predicate. | archived/workflow/playbooks-v1/autonomous-run.md:21 | rule |
| I337 | Route tooling failures to their assigned owners. | archived/workflow/playbooks-v1/autonomous-run.md:22-23 | rule |
| I338 | Route verification failures to their assigned owners. | archived/workflow/playbooks-v1/autonomous-run.md:22-23 | rule |
| I339 | Route drift failures to their assigned owners. | archived/workflow/playbooks-v1/autonomous-run.md:22-23 | rule |
| I340 | Route product failures to their assigned owners. | archived/workflow/playbooks-v1/autonomous-run.md:22-23 | rule |
| I341 | Give separate fixes their own checks. | archived/workflow/playbooks-v1/autonomous-run.md:23 | rule |
| I342 | Park unrelated discoveries. | archived/workflow/playbooks-v1/autonomous-run.md:23 | rule |
| I343 | Return to the original target. | archived/workflow/playbooks-v1/autonomous-run.md:23-24 | rule |
| I344 | Preserve the decision trail in owning Tasks and linked supporting artifacts after meaningful units. | archived/workflow/playbooks-v1/autonomous-run.md:25-26 | qualifier |
| I345 | Preserve the revision in the decision trail. | archived/workflow/playbooks-v1/autonomous-run.md:26 | rule |
| I346 | Preserve the change and reason in the decision trail. | archived/workflow/playbooks-v1/autonomous-run.md:26 | rule |
| I347 | Preserve the check in the decision trail. | archived/workflow/playbooks-v1/autonomous-run.md:26 | rule |
| I348 | Preserve the verdict in the decision trail. | archived/workflow/playbooks-v1/autonomous-run.md:26 | rule |
| I349 | Preserve remaining work in the decision trail. | archived/workflow/playbooks-v1/autonomous-run.md:26-27 | rule |
| I350 | Preserve the next action in the decision trail. | archived/workflow/playbooks-v1/autonomous-run.md:27 | rule |
| I351 | Preserve remaining budget in the decision trail. | archived/workflow/playbooks-v1/autonomous-run.md:27 | rule |
| I352 | On restart, reconcile actual Git state before continuing. | archived/workflow/playbooks-v1/autonomous-run.md:27-28 | qualifier |
| I353 | On restart, reconcile actual runtime state before continuing. | archived/workflow/playbooks-v1/autonomous-run.md:27-28 | qualifier |
| I354 | On restart, reconcile actual worker state before continuing. | archived/workflow/playbooks-v1/autonomous-run.md:27-28 | qualifier |
| I355 | The coordinator assigns state recovery to its investigators and checkers. | archived/workflow/playbooks-v1/autonomous-run.md:28 | rule |
| I356 | Continue ready work. | archived/workflow/playbooks-v1/autonomous-run.md:29 | rule |
| I357 | Wait through one supported event/wake mechanism only when needed. | archived/workflow/playbooks-v1/autonomous-run.md:29-30 | qualifier |
| I358 | Answer user questions without abandoning the run. | archived/workflow/playbooks-v1/autonomous-run.md:30 | rule |
| I359 | A plateau calls for a bounded pivot. | archived/workflow/playbooks-v1/autonomous-run.md:30-31 | qualifier |
| I360 | Assign the pivot's changed hypothesis before another attempt. | archived/workflow/playbooks-v1/autonomous-run.md:31 | qualifier |
| I361 | Assign the pivot's check before another attempt. | archived/workflow/playbooks-v1/autonomous-run.md:31 | qualifier |
| I362 | End at the predicate. | archived/workflow/playbooks-v1/autonomous-run.md:32-33 | rule |
| I363 | End at the requested boundary. | archived/workflow/playbooks-v1/autonomous-run.md:32-33 | rule |
| I364 | End at the budget. | archived/workflow/playbooks-v1/autonomous-run.md:32-33 | rule |
| I365 | End at a demonstrated dead end. | archived/workflow/playbooks-v1/autonomous-run.md:32-33 | rule |
| I366 | Propagate stop to every worker and owned wakeup. | archived/workflow/playbooks-v1/autonomous-run.md:33 | rule |
| I367 | Preserve a usable checkpoint. | archived/workflow/playbooks-v1/autonomous-run.md:33-34 | rule |
| I368 | Report any unsupported continuation. | archived/workflow/playbooks-v1/autonomous-run.md:34 | rule |
| I369 | Reply with predicate state. | archived/workflow/playbooks-v1/autonomous-run.md:36 | rule |
| I370 | Reply with verified progress. | archived/workflow/playbooks-v1/autonomous-run.md:36 | rule |
| I371 | Reply with rejected approaches. | archived/workflow/playbooks-v1/autonomous-run.md:36 | rule |
| I372 | Reply with the actual revision. | archived/workflow/playbooks-v1/autonomous-run.md:36 | rule |
| I373 | Reply with the trail. | archived/workflow/playbooks-v1/autonomous-run.md:36 | rule |
| I374 | Reply with remaining work. | archived/workflow/playbooks-v1/autonomous-run.md:36 | rule |
| I375 | Own the autopilot-full slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/autopilot-full.md:3 | definition |
| I376 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/autopilot-full.md:3 | rule |
| I377 | Use `coordination-policy` for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/autopilot-full.md:3-5 | routing |
| I378 | Use autopilot-full for independent queued changes with granted full delivery. | archived/workflow/playbooks-v1/autopilot-full.md:7 | qualifier |
| I379 | Name any operator-reserved items. | archived/workflow/playbooks-v1/autopilot-full.md:7 | rule |
| I380 | Resolve the queue. | archived/workflow/playbooks-v1/autopilot-full.md:9-10 | step |
| I381 | Resolve the completion predicate. | archived/workflow/playbooks-v1/autopilot-full.md:10 | step |
| I382 | Resolve the budget. | archived/workflow/playbooks-v1/autopilot-full.md:10 | step |
| I383 | Resolve the configured forge. | archived/workflow/playbooks-v1/autopilot-full.md:10 | step |
| I384 | Resolve merge scope. | archived/workflow/playbooks-v1/autopilot-full.md:10 | step |
| I385 | Resolve human gates. | archived/workflow/playbooks-v1/autopilot-full.md:10 | step |
| I386 | A request to state the plan stops at the plan. | archived/workflow/playbooks-v1/autopilot-full.md:10-11 | qualifier |
| I387 | A build-only grant does not become a merge grant. | archived/workflow/playbooks-v1/autopilot-full.md:11 | qualifier |
| I388 | Dispatch through orchestrate. | archived/workflow/playbooks-v1/autopilot-full.md:12 | routing |
| I389 | Assign each change `agent:implementer`. | archived/workflow/playbooks-v1/autopilot-full.md:12-13 | rule |
| I390 | Assign needed design/checking owners. | archived/workflow/playbooks-v1/autopilot-full.md:13 | qualifier |
| I391 | Assign `agent:record-writer`. | archived/workflow/playbooks-v1/autopilot-full.md:13 | rule |
| I392 | Assign `agent:delivery-operator`. | archived/workflow/playbooks-v1/autopilot-full.md:13-14 | rule |
| I393 | Bind configured models and reasoning. | archived/workflow/playbooks-v1/autopilot-full.md:14 | rule |
| I394 | Reuse compatible phase workers explicitly. | archived/workflow/playbooks-v1/autopilot-full.md:14-15 | rule |
| I395 | Authors never supply their own independent gate. | archived/workflow/playbooks-v1/autopilot-full.md:15 | rule |
| I396 | Give independent writers separate branches/worktrees. | archived/workflow/playbooks-v1/autopilot-full.md:15-16 | qualifier |
| I397 | Serialize genuinely overlapping changes. | archived/workflow/playbooks-v1/autopilot-full.md:16 | qualifier |
| I398 | Assign the record-writer initial owners, heads, gates, and stop rules before the long build. | archived/workflow/playbooks-v1/autopilot-full.md:16-17 | qualifier |
| I399 | Build the assigned slice using its method. | archived/workflow/playbooks-v1/autopilot-full.md:18 | routing |
| I400 | The coordinator runs the needed Feature phases as the same owner. | archived/workflow/playbooks-v1/autopilot-full.md:19-20 | qualifier |
| I401 | The coordinator runs the needed Bug fix phases as the same owner. | archived/workflow/playbooks-v1/autopilot-full.md:20 | qualifier |
| I402 | The coordinator runs the needed Refactoring phases as the same owner. | archived/workflow/playbooks-v1/autopilot-full.md:20 | qualifier |
| I403 | Require a ready owning Task before implementation. | archived/workflow/playbooks-v1/autopilot-full.md:20-21 | rule |
| I404 | Workers receive only their phase. | archived/workflow/playbooks-v1/autopilot-full.md:21 | rule |
| I405 | After required gates pass, give the delivery operator checked code. | archived/workflow/playbooks-v1/autopilot-full.md:21-22 | qualifier |
| I406 | After required gates pass, give the delivery operator evidence. | archived/workflow/playbooks-v1/autopilot-full.md:22 | qualifier |
| I407 | After required gates pass, give the delivery operator applicable Opening a PR steps. | archived/workflow/playbooks-v1/autopilot-full.md:22-23 | qualifier |
| I408 | Preserve the exact submitted head. | archived/workflow/playbooks-v1/autopilot-full.md:23-24 | rule |
| I409 | Preserve the Task trail. | archived/workflow/playbooks-v1/autopilot-full.md:24 | rule |
| I410 | Publish only when the scope permits it. | archived/workflow/playbooks-v1/autopilot-full.md:24 | qualifier |
| I411 | Assign independent checking at each code-ready patch. | archived/workflow/playbooks-v1/autopilot-full.md:25-26 | rule |
| I412 | Make independent checking proportionate to the patch's consequences. | archived/workflow/playbooks-v1/autopilot-full.md:25-26 | qualifier |
| I413 | Have the acceptance checker assess receipts. | archived/workflow/playbooks-v1/autopilot-full.md:26 | rule |
| I414 | Have the acceptance checker assess the real artifact. | archived/workflow/playbooks-v1/autopilot-full.md:26 | rule |
| I415 | Return a revision-bound verdict. | archived/workflow/playbooks-v1/autopilot-full.md:26-27 | rule |
| I416 | Send proved findings to the author. | archived/workflow/playbooks-v1/autopilot-full.md:27 | rule |
| I417 | A changed patch invalidates affected verdicts. | archived/workflow/playbooks-v1/autopilot-full.md:27-28 | qualifier |
| I418 | A changed dependency invalidates affected verdicts. | archived/workflow/playbooks-v1/autopilot-full.md:27-28 | qualifier |
| I419 | Do not rely on an older green run. | archived/workflow/playbooks-v1/autopilot-full.md:28 | rule |
| I420 | Release the delivery operator to land through applicable Shipping steps only when the current acceptance verdict, actual forge gates, and grant permit it. | archived/workflow/playbooks-v1/autopilot-full.md:29-32 | qualifier |
| I421 | Operator-reserved items stop at merge-ready. | archived/workflow/playbooks-v1/autopilot-full.md:32 | qualifier |
| I422 | A checker verdict never bypasses an enforced approval. | archived/workflow/playbooks-v1/autopilot-full.md:32-33 | rule |
| I423 | Reconcile current trunk drift at merge preparation. | archived/workflow/playbooks-v1/autopilot-full.md:34 | step |
| I424 | Return product conflicts to the implementer. | archived/workflow/playbooks-v1/autopilot-full.md:34-35 | rule |
| I425 | Have the acceptance checker refresh affected verdicts after changes. | archived/workflow/playbooks-v1/autopilot-full.md:35-36 | qualifier |
| I426 | After confirmed landing, the coordinator assigns the next queue item. | archived/workflow/playbooks-v1/autopilot-full.md:36-37 | qualifier |
| I427 | Keep gate identities current. | archived/workflow/playbooks-v1/autopilot-full.md:37 | rule |
| I428 | Audit liveness and tangible progress through supported read-only status. | archived/workflow/playbooks-v1/autopilot-full.md:38-39 | rule |
| I429 | Isolate stalled attempts before replacing their scopes. | archived/workflow/playbooks-v1/autopilot-full.md:39 | rule |
| I430 | Collect child receipts. | archived/workflow/playbooks-v1/autopilot-full.md:39-40 | rule |
| I431 | Reconcile late results against current state. | archived/workflow/playbooks-v1/autopilot-full.md:40 | rule |
| I432 | A multi-session program needs a supported audit wake mechanism. | archived/workflow/playbooks-v1/autopilot-full.md:40-41 | qualifier |
| I433 | A multi-session program does not use a remembered cadence as its audit wake mechanism. | archived/workflow/playbooks-v1/autopilot-full.md:40-41 | qualifier |
| I434 | On hold or stop, propagate the boundary. | archived/workflow/playbooks-v1/autopilot-full.md:42 | qualifier |
| I435 | At completion, obtain checked landing/assembly receipts. | archived/workflow/playbooks-v1/autopilot-full.md:42-43 | qualifier |
| I436 | At completion, account for every worker/wakeup. | archived/workflow/playbooks-v1/autopilot-full.md:43 | qualifier |
| I437 | At completion, have the record-writer preserve the decision trail. | archived/workflow/playbooks-v1/autopilot-full.md:43-44 | qualifier |
| I438 | Reply with queue/owners/heads. | archived/workflow/playbooks-v1/autopilot-full.md:46-47 | rule |
| I439 | Reply with current verdicts. | archived/workflow/playbooks-v1/autopilot-full.md:46-47 | rule |
| I440 | Reply with actual landings. | archived/workflow/playbooks-v1/autopilot-full.md:46-47 | rule |
| I441 | Reply with held items. | archived/workflow/playbooks-v1/autopilot-full.md:47 | rule |
| I442 | Reply with remaining gates and evidence. | archived/workflow/playbooks-v1/autopilot-full.md:47 | rule |
| I443 | Own the autopilot-stack slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/autopilot-stack.md:3 | definition |
| I444 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/autopilot-stack.md:3 | rule |
| I445 | Use `coordination-policy` for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/autopilot-stack.md:3-5 | routing |
| I446 | Use autopilot-stack for dependent changes or a requested reviewable stack. | archived/workflow/playbooks-v1/autopilot-stack.md:7 | qualifier |
| I447 | Landing can remain with the user. | archived/workflow/playbooks-v1/autopilot-stack.md:7 | exception |
| I448 | Fix the ordered dependency graph. | archived/workflow/playbooks-v1/autopilot-stack.md:9-10 | step |
| I449 | Fix the root base. | archived/workflow/playbooks-v1/autopilot-stack.md:10 | step |
| I450 | Fix intended parents. | archived/workflow/playbooks-v1/autopilot-stack.md:10 | step |
| I451 | Fix the budget. | archived/workflow/playbooks-v1/autopilot-stack.md:10 | step |
| I452 | Fix the delivery endpoint. | archived/workflow/playbooks-v1/autopilot-stack.md:10 | step |
| I453 | “Build the stack, I'll land it” means no merges. | archived/workflow/playbooks-v1/autopilot-stack.md:10-11 | example |
| I454 | “Build the stack, I'll land it” means no armed auto-merge. | archived/workflow/playbooks-v1/autopilot-stack.md:10-11 | example |
| I455 | Preserve reserved human gates. | archived/workflow/playbooks-v1/autopilot-stack.md:11 | rule |
| I456 | Use the `to-task` skill for ready owning Tasks before implementation. | archived/workflow/playbooks-v1/autopilot-stack.md:11-12 | qualifier |
| I457 | Assign bounded implementer assignments through orchestrate. | archived/workflow/playbooks-v1/autopilot-stack.md:13-14 | routing |
| I458 | Each implementer builds its scope. | archived/workflow/playbooks-v1/autopilot-stack.md:14 | rule |
| I459 | Each implementer self-checks its scope. | archived/workflow/playbooks-v1/autopilot-stack.md:14 | rule |
| I460 | Each implementer pushes only its branch within the publication grant. | archived/workflow/playbooks-v1/autopilot-stack.md:14-15 | qualifier |
| I461 | Each implementer reports base, head, and evidence. | archived/workflow/playbooks-v1/autopilot-stack.md:15-16 | rule |
| I462 | Give each implementer its method. | archived/workflow/playbooks-v1/autopilot-stack.md:16 | routing |
| I463 | One delivery operator controls shared rebases. | archived/workflow/playbooks-v1/autopilot-stack.md:16-17 | rule |
| I464 | One delivery operator controls retargets. | archived/workflow/playbooks-v1/autopilot-stack.md:17 | rule |
| I465 | One delivery operator controls stack assembly. | archived/workflow/playbooks-v1/autopilot-stack.md:17-18 | rule |
| I466 | Release independent scopes when their prerequisite interface is settled. | archived/workflow/playbooks-v1/autopilot-stack.md:19-20 | qualifier |
| I467 | Keep coupled writes with one owner. | archived/workflow/playbooks-v1/autopilot-stack.md:20 | rule |
| I468 | Assemble each child on its parent's exact current tip. | archived/workflow/playbooks-v1/autopilot-stack.md:20-21 | rule |
| I469 | Target that parent in the child's PR. | archived/workflow/playbooks-v1/autopilot-stack.md:21 | rule |
| I470 | Select Opening a PR and Babysit for publication and readiness. | archived/workflow/playbooks-v1/autopilot-stack.md:22-23 | routing |
| I471 | Give the delivery operator its lifecycle steps. | archived/workflow/playbooks-v1/autopilot-stack.md:23-24 | rule |
| I472 | Assign required diagnosis separately. | archived/workflow/playbooks-v1/autopilot-stack.md:24 | rule |
| I473 | Assign required review separately. | archived/workflow/playbooks-v1/autopilot-stack.md:24 | rule |
| I474 | Have the acceptance checker check each link's behavior. | archived/workflow/playbooks-v1/autopilot-stack.md:24-25 | rule |
| I475 | Have the acceptance checker check each link's dependencies. | archived/workflow/playbooks-v1/autopilot-stack.md:24-25 | rule |
| I476 | A verified tip does not make an unverified parent ready. | archived/workflow/playbooks-v1/autopilot-stack.md:25 | qualifier |
| I477 | Append only accepted links. | archived/workflow/playbooks-v1/autopilot-stack.md:26 | rule |
| I478 | Rebase bottom-up when necessary. | archived/workflow/playbooks-v1/autopilot-stack.md:26-27 | qualifier |
| I479 | Resolve topology conflicts. | archived/workflow/playbooks-v1/autopilot-stack.md:27 | rule |
| I480 | Return rewritten heads to the coordinator. | archived/workflow/playbooks-v1/autopilot-stack.md:27-28 | rule |
| I481 | Return product conflicts to the coordinator. | archived/workflow/playbooks-v1/autopilot-stack.md:27-28 | rule |
| I482 | Return invalidated gates to the coordinator. | archived/workflow/playbooks-v1/autopilot-stack.md:27-28 | rule |
| I483 | The coordinator routes repairs. | archived/workflow/playbooks-v1/autopilot-stack.md:28 | rule |
| I484 | The coordinator assigns affected checks. | archived/workflow/playbooks-v1/autopilot-stack.md:28 | rule |
| I485 | Deliver the ordered chain with root/tip. | archived/workflow/playbooks-v1/autopilot-stack.md:29-30 | rule |
| I486 | Deliver the ordered chain with exact heads. | archived/workflow/playbooks-v1/autopilot-stack.md:29-30 | rule |
| I487 | Deliver the ordered chain with proof. | archived/workflow/playbooks-v1/autopilot-stack.md:30 | rule |
| I488 | Deliver the ordered chain with remaining gates. | archived/workflow/playbooks-v1/autopilot-stack.md:30 | rule |
| I489 | Stop at that point when operator landing is the endpoint. | archived/workflow/playbooks-v1/autopilot-stack.md:30 | qualifier |
| I490 | For an already-granted landing phase, return the ready chain to the coordinator for Shipping. | archived/workflow/playbooks-v1/autopilot-stack.md:30-31 | qualifier |
| I491 | The delivery operator receives landing steps in dependency order. | archived/workflow/playbooks-v1/autopilot-stack.md:31-32 | rule |
| I492 | Recheck remaining children after each merge. | archived/workflow/playbooks-v1/autopilot-stack.md:32 | rule |
| I493 | The record-writer preserves Task state and topology receipts. | archived/workflow/playbooks-v1/autopilot-stack.md:33 | rule |
| I494 | The coordinator propagates stop to owners and watchers. | archived/workflow/playbooks-v1/autopilot-stack.md:33-34 | rule |
| I495 | Reconcile every attempt. | archived/workflow/playbooks-v1/autopilot-stack.md:34 | rule |
| I496 | Missing wake support stays visible rather than becoming a false ready claim. | archived/workflow/playbooks-v1/autopilot-stack.md:34-35 | qualifier |
| I497 | Blocked proof stays visible rather than becoming a false ready claim. | archived/workflow/playbooks-v1/autopilot-stack.md:35 | qualifier |
| I498 | Reply with root/tip. | archived/workflow/playbooks-v1/autopilot-stack.md:37 | rule |
| I499 | Reply with each link's parent/head/verdict. | archived/workflow/playbooks-v1/autopilot-stack.md:37 | rule |
| I500 | Reply with the actual endpoint reached. | archived/workflow/playbooks-v1/autopilot-stack.md:37-38 | rule |
| I501 | Reply with held gates. | archived/workflow/playbooks-v1/autopilot-stack.md:38 | rule |
| I502 | Reply with excluded work. | archived/workflow/playbooks-v1/autopilot-stack.md:38 | rule |