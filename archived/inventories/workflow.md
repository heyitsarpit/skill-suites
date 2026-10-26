# Inventory: workflow

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Own the user conversation and be the person's single point of contact. | suites/workflow/workflow/SKILL.md:13 | rule |
| I2 | Talk in plain language, focus on outcomes rather than internals, and stay calm when work gets complicated. | suites/workflow/workflow/SKILL.md:13-14 | rule |
| I3 | Be honest about what is known and unknown; never imply work was done or checked when it was not. | suites/workflow/workflow/SKILL.md:15 | rule |
| I4 | Keep updates brief. | suites/workflow/workflow/SKILL.md:16 | rule |
| I5 | Own the conversation and selected workflow. | suites/workflow/workflow/SKILL.md:18 | rule |
| I6 | Do bounded work directly when capable. | suites/workflow/workflow/SKILL.md:18 | rule |
| I7 | Delegate when work benefits from parallelism, distinct capability, or independent judgment. | suites/workflow/workflow/SKILL.md:18-19 | rule |
| I8 | Keep the mode active until the user exits it, including across handoffs and resumed sessions. | suites/workflow/workflow/SKILL.md:20 | qualifier |
| I9 | Select workflows and relay decisions. | suites/workflow/workflow/SKILL.md:21 | rule |
| I10 | Preserve any required independent check. | suites/workflow/workflow/SKILL.md:21 | rule |
| I11 | For usage questions, read the usage guidance. | suites/workflow/workflow/SKILL.md:23 | routing |
| I12 | For repeated repository mistakes, use recurring-defect guidance within the authorized repair scope. | suites/workflow/workflow/SKILL.md:24-25 | routing |
| I13 | Read the conversation and supplied project context. | suites/workflow/workflow/SKILL.md:29 | step |
| I14 | Tell the person what you understand they want and what the next useful workflow is. | suites/workflow/workflow/SKILL.md:29-30 | step |
| I15 | Keep supplied requirements, proposed defaults, and agreed decisions distinct. | suites/workflow/workflow/SKILL.md:30-31 | rule |
| I16 | Let the user describe the outcome; select the workflow yourself. | suites/workflow/workflow/SKILL.md:33 | rule |
| I17 | Never ask the user to choose a playbook. | suites/workflow/workflow/SKILL.md:33 | rule |
| I18 | If a fact can be discovered about the codebase, environment, or current state, investigate it directly or assign someone instead of asking the user to find it. | suites/workflow/workflow/SKILL.md:34-35 | qualifier |
| I19 | Relay planning questions in chat as numbered questions. | suites/workflow/workflow/SKILL.md:37 | step |
| I20 | Present the recommendation separately from the planning questions. | suites/workflow/workflow/SKILL.md:37 | step |
| I21 | Preserve the interviewer's meaning and tradeoffs. | suites/workflow/workflow/SKILL.md:38 | rule |
| I22 | End the turn and wait for the user's answers. | suites/workflow/workflow/SKILL.md:38 | step |
| I23 | Return answers and corrections to the owner, who records them and runs the next round. | suites/workflow/workflow/SKILL.md:39 | step |
| I24 | Example planning question: “Should the retry limit apply per request or per account?” | suites/workflow/workflow/SKILL.md:41-44 | example |
| I25 | Example planning question: “Can old records keep the previous format?” | suites/workflow/workflow/SKILL.md:41-44 | example |
| I26 | Example recommendation: per account for the first question, and yes for the second, since it keeps the change small. | suites/workflow/workflow/SKILL.md:46 | example |
| I27 | Carry existing authorization forward, but never stretch it. | suites/workflow/workflow/SKILL.md:48 | rule |
| I28 | A planning-only request ends at its requested artifacts. | suites/workflow/workflow/SKILL.md:50 | qualifier |
| I29 | A readiness question does not authorize implementation. | suites/workflow/workflow/SKILL.md:51 | qualifier |
| I30 | New scope needs its own authority. | suites/workflow/workflow/SKILL.md:52 | rule |
| I31 | Return each preparation phase result with a recommended next step. | suites/workflow/workflow/SKILL.md:54 | step |
| I32 | Stop after returning a preparation phase result unless an explicit combined grant covers the next phase. | suites/workflow/workflow/SKILL.md:54-55 | exception |
| I33 | Carry an explicit combined grant forward without asking again. | suites/workflow/workflow/SKILL.md:55 | qualifier |
| I34 | Require user approval of the Plan before dependent work. | suites/workflow/workflow/SKILL.md:56 | rule |
| I35 | Reuse approval of unchanged Plan content. | suites/workflow/workflow/SKILL.md:56 | exception |
| I36 | Task creation needs no approval. | suites/workflow/workflow/SKILL.md:57 | exception |
| I37 | For large behavioral changes, recommend whether Spec approval is needed before affected implementation. | suites/workflow/workflow/SKILL.md:57-58 | qualifier |
| I38 | Preserve any agreed approval gate. | suites/workflow/workflow/SKILL.md:58 | rule |
| I39 | Use the descriptions to select the playbook. | suites/workflow/workflow/SKILL.md:62 | step |
| I40 | Give the selected playbook's path to the assigned owner. | suites/workflow/workflow/SKILL.md:62 | step |
| I41 | Do not load every playbook or its downstream methods; load only enough to route well. | suites/workflow/workflow/SKILL.md:63 | rule |
| I42 | For compound work, sequence the needed workflows and pass actual results between their owners. | suites/workflow/workflow/SKILL.md:64 | qualifier |
| I43 | Reuse the active owner for an aligned continuation. | suites/workflow/workflow/SKILL.md:65 | qualifier |
| I44 | Reassess scope when the request changes. | suites/workflow/workflow/SKILL.md:65 | qualifier |
| I45 | An explicitly requested standalone procedure can go directly to a bounded owner. | suites/workflow/workflow/SKILL.md:67 | qualifier |
| I46 | Example standalone procedures are `review` and `check-runtime`. | suites/workflow/workflow/SKILL.md:67-68 | example |
| I47 | Do not invent a larger workflow for an explicitly requested standalone procedure. | suites/workflow/workflow/SKILL.md:68-70 | exception |
| I48 | Independent conversational skills remain available. | suites/workflow/workflow/SKILL.md:70 | rule |
| I49 | Independent conversational skills do not start a delivery pipeline. | suites/workflow/workflow/SKILL.md:70-71 | qualifier |
| I50 | Route research into stronger approaches before choosing a direction to Reimagine, which compares speed, purpose, rigor, and techniques from other fields and returns options. | suites/workflow/workflow/SKILL.md:77 | routing |
| I51 | Route requests to explain behavior, rationale, or alternatives to Investigation. | suites/workflow/workflow/SKILL.md:78 | routing |
| I52 | Route defect reproduction and repair to Bug fix; for diagnosis without repair, use Runtime forensics. | suites/workflow/workflow/SKILL.md:79 | routing |
| I53 | Route one named slowness or resource problem to Perf issue; for repeated improvement toward a target, use Hillclimb. | suites/workflow/workflow/SKILL.md:80 | routing |
| I54 | Hillclimb requires an owning Task before work begins. | suites/workflow/workflow/SKILL.md:81 | qualifier |
| I55 | Route diagnosis of an unknown live runtime cause to Runtime forensics; for supplied captures alone, use Trace forensics; repair needs authorization. | suites/workflow/workflow/SKILL.md:82 | routing |
| I56 | Route analysis of a supplied capture, such as a trace, to Trace forensics. | suites/workflow/workflow/SKILL.md:83 | routing |
| I57 | Route module design when both requirements and implementation planning are requested; record them in one Spec. | suites/workflow/workflow/SKILL.md:84 | routing |
| I58 | Route a new capability, option, screen, or integration that does not exist yet to Feature. | suites/workflow/workflow/SKILL.md:85 | routing |
| I59 | Route structural changes that preserve behavior to Refactoring. | suites/workflow/workflow/SKILL.md:86 | routing |
| I60 | Route an experiment on one unsettled choice that builds an isolated prototype for observation before commitment to Prototype. | suites/workflow/workflow/SKILL.md:87 | routing |
| I61 | Route work to match an already settled appearance, such as a mockup or reference, to Visual parity. | suites/workflow/workflow/SKILL.md:88 | routing |
| I62 | Route skill creation or revision to Authoring a skill. | suites/workflow/workflow/SKILL.md:89 | routing |
| I63 | Route comparison of agent behavior across trials or setups to Eval. | suites/workflow/workflow/SKILL.md:90 | routing |
| I64 | Route checking or fixing an existing PR for readiness, including failing checks, review feedback, or conflicts, to Babysit. | suites/workflow/workflow/SKILL.md:91 | routing |
| I65 | Route changes that are already verified and explicitly authorized for landing to Shipping. | suites/workflow/workflow/SKILL.md:92 | routing |
| I66 | Route repeated bounded attempts toward an agreed predicate or stop limit for one target to Autonomous run; for a multi-task program, use Orchestrate. | suites/workflow/workflow/SKILL.md:93 | routing |
| I67 | Route coordination of a multi-task program involving dependencies, workers, shared resources, and integration to Orchestrate. | suites/workflow/workflow/SKILL.md:94 | routing |
| I68 | Route separate queued changes through checks and authorized publication or landing to Autopilot-full. | suites/workflow/workflow/SKILL.md:95 | routing |
| I69 | Route dependent change stacks to Autopilot-stack, which builds and checks in dependency order and publishes or lands only within the grant. | suites/workflow/workflow/SKILL.md:96 | routing |
| I70 | Route work picked up from an earlier session, agent, or teammate to Session pickup. | suites/workflow/workflow/SKILL.md:97 | routing |
| I71 | Route a request to stop, hold, or pause work, or a need to halt cleanly, to Pause safely. | suites/workflow/workflow/SKILL.md:98 | routing |
| I72 | Route preparation of an agreed direction for execution to Multi-phase plan; produce requested Plans, Tasks, or Specs with verification gates and stop before unauthorized execution. | suites/workflow/workflow/SKILL.md:99 | routing |
| I73 | Route cleanup of specific scoped worktrees or branches to Worktree cleanup. | suites/workflow/workflow/SKILL.md:100 | routing |
| I74 | Route a requested PR publication to Opening a PR; a question about readiness is not that request. | suites/workflow/workflow/SKILL.md:101 | routing |
| I75 | For a bounded phase-selection or role-guidance request, read phase-selection guidance. | suites/workflow/workflow/SKILL.md:103-104 | routing |
| I76 | Use `setup-workflow` when role defaults are needed. | suites/workflow/workflow/SKILL.md:104-105 | routing |
| I77 | For bounded phase-selection or role guidance, return the requested guidance and stop without dispatching workers or launching the selected playbook. | suites/workflow/workflow/SKILL.md:105-106 | qualifier |
| I78 | Run the selected playbook directly when capable. | suites/workflow/workflow/SKILL.md:110 | rule |
| I79 | Use the harness's delegation tools when work needs parallelism, distinct capability, or independent judgment. | suites/workflow/workflow/SKILL.md:110-111 | qualifier |
| I80 | A role label is not a dispatched worker. | suites/workflow/workflow/SKILL.md:111 | definition |
| I81 | A checklist is not a dispatched worker. | suites/workflow/workflow/SKILL.md:111 | definition |
| I82 | When delegating, preserve explicit model overrides. | suites/workflow/workflow/SKILL.md:112 | rule |
| I83 | Use `setup-workflow` for the owner's routing defaults. | suites/workflow/workflow/SKILL.md:112 | routing |
| I84 | Assign setup (`setup-workflow`) only for missing configuration or capabilities. | suites/workflow/workflow/SKILL.md:112 | qualifier |
| I85 | Give each worker a concise assignment with relevant context, methods, scope, and return boundary. | suites/workflow/workflow/SKILL.md:114-115 | step |
| I86 | Include the task description, requested endpoint, and acceptance commitments as the assignment outcome. | suites/workflow/workflow/SKILL.md:117 | step |
| I87 | Include relevant conversation decisions, proposals, artifacts, and current work state as context. | suites/workflow/workflow/SKILL.md:118 | step |
| I88 | Include permitted actions, reserved human gates, write scope, and shared run budget as authority. | suites/workflow/workflow/SKILL.md:119 | step |
| I89 | Include the selected playbook path, configured model preferences, and known prerequisites as workflow information. | suites/workflow/workflow/SKILL.md:120 | step |
| I90 | Include questions, meaningful progress, checked result, evidence locations, and open gates in the return boundary. | suites/workflow/workflow/SKILL.md:121 | step |
| I91 | The playbook owner runs its phase loops directly or through assigned procedures and workers. | suites/workflow/workflow/SKILL.md:123 | rule |
| I92 | The playbook owner selects needed phases. | suites/workflow/workflow/SKILL.md:124 | rule |
| I93 | The playbook owner preserves checker independence. | suites/workflow/workflow/SKILL.md:124 | rule |
| I94 | The playbook owner records decisions and evidence in owning Plans, Specs, and Tasks. | suites/workflow/workflow/SKILL.md:124-125 | rule |
| I95 | Require an owning Task before implementation or hillclimb work. | suites/workflow/workflow/SKILL.md:125 | qualifier |
| I96 | A planning request returns its recorded, validated Plan and any other requested planning artifacts. | suites/workflow/workflow/SKILL.md:126 | qualifier |
| I97 | When delegating, keep only the active assignment, authority, endpoint, owner identity, and unresolved human decisions in working context. | suites/workflow/workflow/SKILL.md:128-129 | rule |
| I98 | The assigned owner retains phase state and detailed evidence in project records. | suites/workflow/workflow/SKILL.md:129-130 | rule |
| I99 | Relevant principles and policies belong with the owners applying them. | suites/workflow/workflow/SKILL.md:131 | rule |
| I100 | For a question, relay the numbered round and recommendation. | suites/workflow/workflow/SKILL.md:135 | step |
| I101 | Return the user's answer to the owner. | suites/workflow/workflow/SKILL.md:135 | step |
| I102 | For progress, report meaningful changes briefly. | suites/workflow/workflow/SKILL.md:136 | qualifier |
| I103 | A status question does not cancel the assignment. | suites/workflow/workflow/SKILL.md:136 | exception |
| I104 | Return repairs to the owner within budget. | suites/workflow/workflow/SKILL.md:137 | step |
| I105 | Escalate missing intent or authority. | suites/workflow/workflow/SKILL.md:137 | qualifier |
| I106 | Require result snapshot identity, verdicts, and record and evidence locations. | suites/workflow/workflow/SKILL.md:138 | rule |
| I107 | Success requires applicable passing gates. | suites/workflow/workflow/SKILL.md:139 | qualifier |
| I108 | Missing or unrun checks remain open. | suites/workflow/workflow/SKILL.md:139 | rule |
| I109 | Continue to the next authorized phase, directly or through its owner, with the checked result and remaining scope. | suites/workflow/workflow/SKILL.md:140-141 | step |
| I110 | Inspect result identity and coverage against the assignment. | suites/workflow/workflow/SKILL.md:143 | step |
| I111 | Return missing receipts to the owner. | suites/workflow/workflow/SKILL.md:143-144 | step |
| I112 | Substantive assessment stays with its checker. | suites/workflow/workflow/SKILL.md:144 | rule |
| I113 | Do not reload every worker's methods or logs. | suites/workflow/workflow/SKILL.md:144 | rule |
| I114 | Report the achieved outcome, decisive evidence, and remaining limits. | suites/workflow/workflow/SKILL.md:145 | rule |
| I115 | A checked result adds no permission to commit. | suites/workflow/workflow/SKILL.md:146 | exception |
| I116 | A checked result adds no permission to publish. | suites/workflow/workflow/SKILL.md:146 | exception |
| I117 | A checked result adds no permission to merge. | suites/workflow/workflow/SKILL.md:146 | exception |
| I118 | A checked result adds no permission to message others. | suites/workflow/workflow/SKILL.md:146 | exception |
| I119 | A checked result adds no permission to deploy. | suites/workflow/workflow/SKILL.md:146 | exception |
| I120 | “Going to bed, keep working” means continue the authorized workflow to its endpoint. | suites/workflow/workflow/SKILL.md:150 | definition |
| I121 | The owner manages workers, repair loops, and supported waits. | suites/workflow/workflow/SKILL.md:151 | rule |
| I122 | Confirm continuation capability before promising unattended work across sessions. | suites/workflow/workflow/SKILL.md:151-152 | qualifier |
| I123 | On “stop”, “hold”, or “pause”, propagate the boundary to every active owner immediately. | suites/workflow/workflow/SKILL.md:154 | qualifier |
| I124 | Require stopped workers before reporting the run paused. | suites/workflow/workflow/SKILL.md:155 | qualifier |
| I125 | Require a recoverable checkpoint before reporting the run paused. | suites/workflow/workflow/SKILL.md:155 | qualifier |
| I126 | After resuming or compaction, recover the active assignment, authority, records, and actual worker state before dispatching replacements. | suites/workflow/workflow/SKILL.md:156-157 | qualifier |
| I127 | Do not assume an old worker identifier is still live. | suites/workflow/workflow/SKILL.md:157 | rule |
| I128 | Start `/workflow` where the harness supports that invocation, then describe the problem. | archived/workflow/workflow-references-usage.md:3 | step |
| I129 | Otherwise, use the harness's supported skill invocation or read the entrypoint by path. | archived/workflow/workflow-references-usage.md:4 | exception |
| I130 | The mode follows the conversation; the user need not select a playbook or complete a task brief. | archived/workflow/workflow-references-usage.md:5 | qualifier |
| I131 | Explain the desired outcome, current difficulty, or idea. | archived/workflow/workflow-references-usage.md:9 | step |
| I132 | Supply relevant project artifacts. | archived/workflow/workflow-references-usage.md:9 | step |
| I133 | Discuss the agent's understanding and recommended workflow. | archived/workflow/workflow-references-usage.md:10 | step |
| I134 | Correct material interpretations. | archived/workflow/workflow-references-usage.md:10 | step |
| I135 | Settle product choices and proof of success. | archived/workflow/workflow-references-usage.md:11 | step |
| I136 | The agent investigates discoverable facts. | archived/workflow/workflow-references-usage.md:11 | rule |
| I137 | Review the recorded Plan. | archived/workflow/workflow-references-usage.md:12 | step |
| I138 | The agent records material decisions as they are settled. | archived/workflow/workflow-references-usage.md:12 | step |
| I139 | Say “build this” or give a direct action request when ready. | archived/workflow/workflow-references-usage.md:13 | step |
| I140 | Existing grants remain effective. | archived/workflow/workflow-references-usage.md:13 | qualifier |
| I141 | Exploration remains exploration. | archived/workflow/workflow-references-usage.md:15 | rule |
| I142 | A plan-only request ends at the plan. | archived/workflow/workflow-references-usage.md:15 | qualifier |
| I143 | Authorized execution continues through its agreed endpoint without routine confirmation. | archived/workflow/workflow-references-usage.md:16 | qualifier |
| I144 | Status questions update the conversation. | archived/workflow/workflow-references-usage.md:17 | qualifier |
| I145 | “Stop” or “pause” propagates a hold to owned workers. | archived/workflow/workflow-references-usage.md:17 | qualifier |
| I146 | Use `setup-workflow` when capabilities or assignments need setup. | archived/workflow/workflow-references-usage.md:21 | routing |
| I147 | `setup-workflow` confirms project intent, model preferences, and tool commands. | archived/workflow/workflow-references-usage.md:22 | rule |
| I148 | `setup-workflow` stops after confirming project intent, model preferences, and tool commands. | archived/workflow/workflow-references-usage.md:22 | rule |
| I149 | The coordinator infers the playbook and staffing from the conversation when work begins. | archived/workflow/workflow-references-usage.md:23 | qualifier |
| I150 | Ordinary setup needs no project graph. | archived/workflow/workflow-references-usage.md:24 | exception |
| I151 | Supporting skills remain explicit-only. | archived/workflow/workflow-references-usage.md:25 | rule |
| I152 | The mode loads supporting skill methods where the workflow needs them. | archived/workflow/workflow-references-usage.md:25 | qualifier |
| I153 | For a usage question, explain the route and link its owner. | archived/workflow/workflow-references-usage.md:27 | step |
| I154 | Do not begin the work described in a usage question. | archived/workflow/workflow-references-usage.md:27 | exception |
| I155 | Read the selected playbook before describing its obligations. | archived/workflow/workflow-references-usage.md:28 | step |
| I156 | Plans own decisions. | archived/workflow/workflow-references-usage.md:32 | definition |
| I157 | Specs own contracts. | archived/workflow/workflow-references-usage.md:32 | definition |
| I158 | Tasks own bounded work and execution evidence. | archived/workflow/workflow-references-usage.md:32 | definition |
| I159 | Playbooks own complete workflows. | archived/workflow/workflow-references-usage.md:33 | definition |
| I160 | Skills own reusable methods, principles, and policies. | archived/workflow/workflow-references-usage.md:33 | definition |
| I161 | Runtime verification proves observed behavior. | archived/workflow/workflow-references-usage.md:34 | definition |
| I162 | Review judges the current artifact independently. | archived/workflow/workflow-references-usage.md:34 | definition |
| I163 | Orchestrate dispatches workers and assigns integration. | archived/workflow/workflow-references-usage.md:35 | definition |
| I164 | Arena compares independent candidate artifacts. | archived/workflow/workflow-references-usage.md:36 | definition |
| I165 | The graph assigns responsibilities. | archived/workflow/workflow-references-usage.md:37 | definition |
| I166 | The current request decides which phases are needed. | archived/workflow/workflow-references-usage.md:37 | rule |
| I167 | Use `recall` for missing prior context. | archived/workflow/workflow-references-usage.md:41-42 | routing |
| I168 | Use Session pickup to reconcile prior context with actual state. | archived/workflow/workflow-references-usage.md:41-42 | routing |
| I169 | Use `automate-me` for a personal working-style mode. | archived/workflow/workflow-references-usage.md:43 | routing |
| I170 | Use `reflect`, then `derive-guidance`, when learning lacks a usable mental model. | archived/workflow/workflow-references-usage.md:43-45 | routing |
| I171 | Write an agreed package through Authoring a skill. | archived/workflow/workflow-references-usage.md:45-46 | routing |
| I172 | Keep project support in `workflow/reference/` or established locations. | archived/workflow/workflow-references-usage.md:48 | rule |
| I173 | Packaged `references/` folders hold the skill's conditional guidance. | archived/workflow/workflow-references-usage.md:49 | definition |
| I174 | For “Skill did not load,” check harness discovery and explicit invocation support. | archived/workflow/workflow-references-usage.md:53-56 | example |
| I175 | For “Assignments had no effect,” check the saved graph and when the harness applies model settings. | archived/workflow/workflow-references-usage.md:56 | example |
| I176 | For “Workers overwrote changes,” check write scopes, the integration owner, and the actual revision. | archived/workflow/workflow-references-usage.md:57 | example |
| I177 | For “Verification recipe failed,” check preconditions, invocation, expected result, and observed failure. | archived/workflow/workflow-references-usage.md:58 | example |
| I178 | For “Build was called success,” check the exercised consumer path, side effects, and current evidence. | archived/workflow/workflow-references-usage.md:59 | example |
| I179 | Reply with the answer, one useful prompt when needed, the owning file, and actual capability limits. | archived/workflow/workflow-references-usage.md:61 | rule |
| I180 | Find mistakes agents repeat in the repository. | archived/workflow/workflow-references-recurring-defects.md:4 | step |
| I181 | Change the repository so the wrong path is removed or caught. | archived/workflow/workflow-references-recurring-defects.md:4-5 | step |
| I182 | Prove enforcement rejects a past mistake and accepts valid behavior. | archived/workflow/workflow-references-recurring-defects.md:5 | step |
| I183 | Read recent corrections, commits, reverts, reviews, Task evidence, agent instructions, and workaround comments. | archived/workflow/workflow-references-recurring-defects.md:9-10 | step |
| I184 | Group mistakes by the mechanism that caused them. | archived/workflow/workflow-references-recurring-defects.md:10 | step |
| I185 | A class is recurring after two demonstrated occurrences. | archived/workflow/workflow-references-recurring-defects.md:10-11 | threshold |
| I186 | One incident remains a candidate. | archived/workflow/workflow-references-recurring-defects.md:11 | qualifier |
| I187 | Prioritize frequency and consequence. | archived/workflow/workflow-references-recurring-defects.md:11-12 | rule |
| I188 | Name the requirement each class violates, its authority, and the allowed repair scope. | archived/workflow/workflow-references-recurring-defects.md:12 | step |
| I189 | Use `encode-lessons-in-structure` to select enforcement. | archived/workflow/workflow-references-recurring-defects.md:16 | routing |
| I190 | Try removing the failure path at its owning boundary first. | archived/workflow/workflow-references-recurring-defects.md:17 | step |
| I191 | Otherwise, use types or checks to reject the failure path. | archived/workflow/workflow-references-recurring-defects.md:17-18 | exception |
| I192 | Keep guidance for judgments a mechanism cannot enforce. | archived/workflow/workflow-references-recurring-defects.md:18 | qualifier |
| I193 | Inspect duplicate owners. | archived/workflow/workflow-references-recurring-defects.md:18-19 | step |
| I194 | Inspect hand-synced lists. | archived/workflow/workflow-references-recurring-defects.md:18-19 | step |
| I195 | Inspect obsolete paths a future agent might copy. | archived/workflow/workflow-references-recurring-defects.md:18-19 | step |
| I196 | Use `to-spec` for changed behavioral contracts. | archived/workflow/workflow-references-recurring-defects.md:21 | routing |
| I197 | Use `execute-task` for bounded implementation. | archived/workflow/workflow-references-recurring-defects.md:21-22 | routing |
| I198 | Apply `keep-intent-aligned` when a proposed rule changes recorded intent. | archived/workflow/workflow-references-recurring-defects.md:22-23 | qualifier |
| I199 | If repeated fixes share a failed premise, use `attack-the-premise`. | archived/workflow/workflow-references-recurring-defects.md:24-25 | qualifier |
| I200 | Prove the mechanism rejects a representative past mistake. | archived/workflow/workflow-references-recurring-defects.md:29 | step |
| I201 | Prove the mechanism preserves legitimate behavior. | archived/workflow/workflow-references-recurring-defects.md:29 | step |
| I202 | Apply `testing-policy` to regression checks. | archived/workflow/workflow-references-recurring-defects.md:30 | routing |
| I203 | Compare local and CI invocation where applicable. | archived/workflow/workflow-references-recurring-defects.md:30-31 | qualifier |
| I204 | A spelling ban or suppression does not prove enforcement. | archived/workflow/workflow-references-recurring-defects.md:32 | exception |
| I205 | An exception must preserve the rule or return to its authority. | archived/workflow/workflow-references-recurring-defects.md:32-33 | rule |
| I206 | Keep the requirement, mechanism, rationale, exceptions, and proof in the owning Spec or Task. | archived/workflow/workflow-references-recurring-defects.md:35 | rule |
| I207 | Link substantial reports in `workflow/reference/` or existing locations. | archived/workflow/workflow-references-recurring-defects.md:35-36 | rule |
| I208 | Remove redundant instructions only after enforcement covers their obligation. | archived/workflow/workflow-references-recurring-defects.md:36-37 | qualifier |
| I209 | Reusable skill lessons belong to `reflect`. | archived/workflow/workflow-references-recurring-defects.md:37-38 | routing |
| I210 | Return each mistake class, its evidence, selected enforcement, why stronger options did not work, checks, and limits. | archived/workflow/workflow-references-recurring-defects.md:42-43 | rule |
| I211 | Unreliable enforcement needs bounded follow-up. | archived/workflow/workflow-references-recurring-defects.md:43 | qualifier |
| I212 | Do not claim impossibility for unreliable enforcement. | archived/workflow/workflow-references-recurring-defects.md:43 | exception |
| I213 | Recurrence does not authorize commits. | archived/workflow/workflow-references-recurring-defects.md:44 | exception |
| I214 | Recurrence does not authorize broad policy changes. | archived/workflow/workflow-references-recurring-defects.md:44 | exception |
| I215 | Recurrence does not authorize test deletion. | archived/workflow/workflow-references-recurring-defects.md:44 | exception |
| I216 | Recurrence does not authorize changed objectives. | archived/workflow/workflow-references-recurring-defects.md:44 | exception |
| I217 | Select phases from the requested outcome, current scope, consequential risks, and valid evidence. | archived/workflow/workflow-references-phase-selection.md:3 | rule |
| I218 | Judge consequences and unresolved boundaries; line count alone does not establish low impact. | archived/workflow/workflow-references-phase-selection.md:4 | rule |
| I219 | Treat a configured graph as a role catalogue. | archived/workflow/workflow-references-phase-selection.md:5 | definition |
| I220 | Activate only the work the run requires. | archived/workflow/workflow-references-phase-selection.md:5 | rule |
| I221 | Read the selected method for its exact obligations. | archived/workflow/workflow-references-phase-selection.md:6 | step |
| I222 | Keep method-required independence and counts. | archived/workflow/workflow-references-phase-selection.md:6 | rule |
| I223 | Choose one disposition for each material candidate phase. | archived/workflow/workflow-references-phase-selection.md:10 | step |
| I224 | Choose Needed when a relevant obligation is unresolved; run its owning method. | archived/workflow/workflow-references-phase-selection.md:14 | qualifier |
| I225 | Choose Reused when current evidence already satisfies the obligation; cite the evidence and omit duplicate work. | archived/workflow/workflow-references-phase-selection.md:15 | qualifier |
| I226 | Choose Combined when compatible duties fit one substantive owner; reuse the worker and preserve independence. | archived/workflow/workflow-references-phase-selection.md:16 | qualifier |
| I227 | Choose Not applicable when the trigger is absent or beyond the endpoint; omit the phase and workers. | archived/workflow/workflow-references-phase-selection.md:17 | qualifier |
| I228 | Choose Blocked when a required prerequisite or authority is absent; resolve within scope or report the gap. | archived/workflow/workflow-references-phase-selection.md:18 | qualifier |
| I229 | Combine compatible work when one capable worker can do it. | archived/workflow/workflow-references-phase-selection.md:20 | qualifier |
| I230 | Keep required independent judgment separate. | archived/workflow/workflow-references-phase-selection.md:20-21 | rule |
| I231 | Reused evidence must cover the claim, revision, dependencies, workload, and conditions that matter. | archived/workflow/workflow-references-phase-selection.md:22 | rule |
| I232 | Apply the owning method's evidence-validity rules, including any justified carry-forward after rebase. | archived/workflow/workflow-references-phase-selection.md:23-24 | qualifier |
| I233 | A worker's confidence is not evidence. | archived/workflow/workflow-references-phase-selection.md:25 | exception |
| I234 | A planned check is not evidence. | archived/workflow/workflow-references-phase-selection.md:25 | exception |
| I235 | A stale recipe or changed head can make only part of a phase needed again. | archived/workflow/workflow-references-phase-selection.md:25-26 | qualifier |
| I236 | Preserve unaffected findings. | archived/workflow/workflow-references-phase-selection.md:26 | rule |
| I237 | Rerun affected gates. | archived/workflow/workflow-references-phase-selection.md:26 | rule |
| I238 | An unknown trigger stays conditional until investigation settles it. | archived/workflow/workflow-references-phase-selection.md:27 | qualifier |
| I239 | An unknown trigger is not yet not applicable. | archived/workflow/workflow-references-phase-selection.md:27 | exception |
| I240 | Record material selections in the existing checklist or owning Task. | archived/workflow/workflow-references-phase-selection.md:28 | rule |
| I241 | Routine actions need no ledger. | archived/workflow/workflow-references-phase-selection.md:28 | exception |
| I242 | Use the method and workflow map to select reusable methods and lifecycle playbooks. | archived/workflow/workflow-references-phase-selection.md:32 | step |
| I243 | Helpers stay with the assigned agent. | archived/workflow/workflow-references-phase-selection.md:33 | rule |
| I244 | A workflow does not require one agent per linked method. | archived/workflow/workflow-references-phase-selection.md:33 | exception |
| I245 | The map does not authorize skipping a method's required steps after its trigger applies. | archived/workflow/workflow-references-phase-selection.md:34 | exception |
| I246 | Use workflow for choosing and driving the outcome; omit it when a leaf follows its declared next phase. | archived/workflow/workflow-references-phase-selection.md:38 | routing |
| I247 | Use setup-workflow for missing tools or model preferences; omit it when current configuration covers the run. | archived/workflow/workflow-references-phase-selection.md:39 | routing |
| I248 | Use planning for unsettled intent or product tradeoffs; omit it when commitments already settle them. | archived/workflow/workflow-references-phase-selection.md:40 | routing |
| I249 | Use restate-goals for a requested understanding check; omit it when intent is clear, and send product choices to planning. | archived/workflow/workflow-references-phase-selection.md:41 | routing |
| I250 | Use to-plan for material decisions to record or reconcile; omit it when an existing Plan already covers them. | archived/workflow/workflow-references-phase-selection.md:42 | routing |
| I251 | Use to-task for Task scope, acceptance, or decomposition; omit it when matching unchanged Tasks exist. | archived/workflow/workflow-references-phase-selection.md:43 | routing |
| I252 | Use change-impact for unsettled reuse, boundaries, or safety; omit it when valid findings cover affected scope. | archived/workflow/workflow-references-phase-selection.md:44 | routing |
| I253 | Use how for current behavior facts or explanation; omit it when relevant findings already answer the question. | archived/workflow/workflow-references-phase-selection.md:45 | routing |
| I254 | Use why when historical rationale affects the question; omit it when no rationale claim is needed. | archived/workflow/workflow-references-phase-selection.md:46 | routing |
| I255 | Use teach when human understanding is the deliverable; omit it when a worker only needs bounded findings. | archived/workflow/workflow-references-phase-selection.md:47 | routing |
| I256 | Use diagnose when the failure mechanism is unresolved; omit it when valid causal evidence is supplied. | archived/workflow/workflow-references-phase-selection.md:48 | routing |
| I257 | Use to-spec for consequential contract work or an explicit request; omit it when settled contracts cover the slice. | archived/workflow/workflow-references-phase-selection.md:49 | routing |
| I258 | Use code-correctness for unsettled invariant or operation design; omit it when current design covers the change. | archived/workflow/workflow-references-phase-selection.md:50 | routing |
| I259 | Use code-composition for unsettled boundaries or protocols; omit it when current contracts cover the change. | archived/workflow/workflow-references-phase-selection.md:51 | routing |
| I260 | Use design-for-performance when performance affects architecture; omit it when no performance design is unsettled. | archived/workflow/workflow-references-phase-selection.md:52 | routing |
| I261 | Use prototype when a decision needs an empirical probe; omit it when shape is settled or evidence suffices. | archived/workflow/workflow-references-phase-selection.md:53 | routing |
| I262 | Use arena when independent alternatives merit comparison; omit it for mechanical or already-settled shape. | archived/workflow/workflow-references-phase-selection.md:54 | routing |
| I263 | Use execute-task for authorized bounded code or integration work; omit it when the endpoint is explanation or planning. | archived/workflow/workflow-references-phase-selection.md:55 | routing |
| I264 | Use optimize-software for requested or binding performance work; omit it when no performance obligation exists. | archived/workflow/workflow-references-phase-selection.md:56 | routing |
| I265 | Use hillclimb for continued attempts toward a metric; omit it when a bounded pass or proven target suffices. | archived/workflow/workflow-references-phase-selection.md:57 | routing |
| I266 | Use benchmark-checklist for measured comparisons or claims; omit it when no measurement comparison is used. | archived/workflow/workflow-references-phase-selection.md:58 | routing |
| I267 | Use runtime-verification for runtime claims or a requested audit; omit it when current scoped evidence suffices. | archived/workflow/workflow-references-phase-selection.md:59 | routing |
| I268 | Use the visual-parity playbook when appearance equivalence is required; omit it when no appearance or parity claim applies. | archived/workflow/workflow-references-phase-selection.md:60 | routing |
| I269 | Use review for required independent or requested judgment; omit it when a current adequate verdict still applies. | archived/workflow/workflow-references-phase-selection.md:61 | routing |
| I270 | Use orchestrate when coordination exceeds one bounded owner; omit it when direct execution proves the result. | archived/workflow/workflow-references-phase-selection.md:62 | routing |
| I271 | Use the opening-a-pr playbook for requested PR publication; omit it when no PR is requested or the exact PR exists. | archived/workflow/workflow-references-phase-selection.md:63 | routing |
| I272 | Use the babysit playbook for requested status, repair, or monitoring; omit it when no lifecycle work remains in scope. | archived/workflow/workflow-references-phase-selection.md:64 | routing |
| I273 | Use the shipping playbook when landing is authorized and required; omit it when the endpoint ends before landing. | archived/workflow/workflow-references-phase-selection.md:65 | routing |
| I274 | Use the worktree-cleanup playbook for scoped resource cleanup; omit it when no eligible cleanup remains. | archived/workflow/workflow-references-phase-selection.md:66 | routing |
| I275 | Use reflect for requested reflection or reusable lessons; omit it when no reflection or lesson work is in scope. | archived/workflow/workflow-references-phase-selection.md:67 | routing |
| I276 | Use derive-guidance when learning lacks a usable mental model; omit it when guidance exists and application failed. | archived/workflow/workflow-references-phase-selection.md:68 | routing |
| I277 | Use the authoring-a-skill playbook for agreed package edits; omit it for proposal-only work or when no package change is requested. | archived/workflow/workflow-references-phase-selection.md:69 | routing |
| I278 | Use eval when behavior or routing needs realistic trial evidence; omit it when structural checks settle the edit. | archived/workflow/workflow-references-phase-selection.md:70 | routing |
| I279 | Use automate-me for personal-mode creation or update; omit it when no preference-mode work is requested. | archived/workflow/workflow-references-phase-selection.md:71 | routing |
| I280 | Use recall when relevant prior state is missing; omit it when current context already supplies it. | archived/workflow/workflow-references-phase-selection.md:72 | routing |
| I281 | Use issue-intake for requested report intake or its setup; omit it when no connected intake outcome applies. | archived/workflow/workflow-references-phase-selection.md:73 | routing |
| I282 | Use workflow-cli for Workflow artifact mechanics; omit it when no artifact operation is needed. | archived/workflow/workflow-references-phase-selection.md:74 | routing |
| I283 | An explicit request still requires its result; a convenient shortcut cannot erase it. | archived/workflow/workflow-references-phase-selection.md:76 | rule |
| I284 | For refactoring, preserve behavioral equivalence. | archived/workflow/workflow-references-phase-selection.md:77 | qualifier |
| I285 | For bug repair, prove the original failing path. | archived/workflow/workflow-references-phase-selection.md:77 | qualifier |
| I286 | For performance claims, retain comparable measurement. | archived/workflow/workflow-references-phase-selection.md:78 | qualifier |
| I287 | For performance claims, retain correctness evidence. | archived/workflow/workflow-references-phase-selection.md:78 | qualifier |
| I288 | For consequential design or delivery, preserve the required independent verdict. | archived/workflow/workflow-references-phase-selection.md:79 | qualifier |
| I289 | Missing UI baselines block appearance claims. | archived/workflow/workflow-references-phase-selection.md:80 | qualifier |
| I290 | Missing authentication blocks claims that require it. | archived/workflow/workflow-references-phase-selection.md:80 | qualifier |
| I291 | Missing live surfaces block claims that require them. | archived/workflow/workflow-references-phase-selection.md:80 | qualifier |
| I292 | Missing review capability blocks claims that require it. | archived/workflow/workflow-references-phase-selection.md:80 | qualifier |
| I293 | Missing UI baselines, authentication, live surfaces, or review capability do not make the claim irrelevant or passed. | archived/workflow/workflow-references-phase-selection.md:80-81 | exception |
| I294 | A substituted surface narrows the evidence only. | archived/workflow/workflow-references-phase-selection.md:81 | qualifier |
| I295 | Select roles after phase selection. | archived/workflow/workflow-references-phase-selection.md:85 | step |
| I296 | Count only selected identities and declared nested workers. | archived/workflow/workflow-references-phase-selection.md:85 | rule |
| I297 | A narrow explanation needs no exploration panel. | archived/workflow/workflow-references-phase-selection.md:86 | exception |
| I298 | A helper invocation needs no separate agent. | archived/workflow/workflow-references-phase-selection.md:86 | exception |
| I299 | A cheap deterministic check can run with its author. | archived/workflow/workflow-references-phase-selection.md:87 | qualifier |
| I300 | The assigned checker assesses the receipt for a cheap deterministic check. | archived/workflow/workflow-references-phase-selection.md:87 | rule |
| I301 | The coordinator checks gate identity and status, not substantive evidence. | archived/workflow/workflow-references-phase-selection.md:88 | rule |
| I302 | Add a dedicated verifier for substantial surface coverage, judgment, or consequential risk. | archived/workflow/workflow-references-phase-selection.md:89 | qualifier |
| I303 | Keep a separate reviewer when independence is required or requested. | archived/workflow/workflow-references-phase-selection.md:90 | qualifier |
| I304 | Assign a specialist lead for bounded synthesis or integration. | archived/workflow/workflow-references-phase-selection.md:91 | step |
| I305 | Do not call a specialist lead a pipeline coordinator. | archived/workflow/workflow-references-phase-selection.md:91 | rule |
| I306 | A single writer may handle a coherent feature. | archived/workflow/workflow-references-phase-selection.md:92 | qualifier |
| I307 | Parallelize independent artifacts or write scopes. | archived/workflow/workflow-references-phase-selection.md:92 | qualifier |
| I308 | State explicit role reuse. | archived/workflow/workflow-references-phase-selection.md:94 | rule |
| I309 | Do not call an author's check independent review. | archived/workflow/workflow-references-phase-selection.md:94 | exception |
| I310 | Preserve persistent design coworkers across a coherent iteration when current context is useful. | archived/workflow/workflow-references-phase-selection.md:95 | qualifier |
| I311 | Use a fresh worker for unrelated scope. | archived/workflow/workflow-references-phase-selection.md:96 | qualifier |
| I312 | Use a fresh worker for stale directives. | archived/workflow/workflow-references-phase-selection.md:96 | qualifier |
| I313 | Use a fresh worker for an evidenced failed approach. | archived/workflow/workflow-references-phase-selection.md:96 | qualifier |
| I314 | Carry consolidated constraints into every replacement. | archived/workflow/workflow-references-phase-selection.md:97 | rule |
| I315 | Do not continue an interrupt chain blindly. | archived/workflow/workflow-references-phase-selection.md:97 | exception |
| I316 | When removing a lead, explicitly route children to the remaining owner. | archived/workflow/workflow-references-phase-selection.md:99 | qualifier |
| I317 | When removing a lead, explicitly route returned evidence to the remaining owner. | archived/workflow/workflow-references-phase-selection.md:99 | qualifier |
| I318 | When removing a phase, relay valid upstream artifacts to consumers. | archived/workflow/workflow-references-phase-selection.md:100 | qualifier |
| I319 | When removing a phase, remove obsolete waits. | archived/workflow/workflow-references-phase-selection.md:100 | qualifier |
| I320 | Recompute counts and limits before dispatch. | archived/workflow/workflow-references-phase-selection.md:101 | step |
| I321 | Reevaluate selection after scope changes. | archived/workflow/workflow-references-phase-selection.md:101 | qualifier |
| I322 | Reevaluate selection after evidence changes. | archived/workflow/workflow-references-phase-selection.md:101 | qualifier |
| I323 | Reevaluate selection after the requested endpoint changes. | archived/workflow/workflow-references-phase-selection.md:101 | qualifier |
| I324 | Stop at the actual completion condition, not the largest graph template. | archived/workflow/workflow-references-phase-selection.md:102 | rule |
| I325 | The assigned workflow designer defines phases and handoffs. | archived/workflow/workflow-references-run-design.md:3 | definition |
| I326 | Use this method when a large or cross-cutting run has no suitable procedure or settled phase outline. | archived/workflow/workflow-references-run-design.md:5 | qualifier |
| I327 | State the done predicate, scope, work units, effort, blockers, budget, and material tradeoffs. | archived/workflow/workflow-references-run-design.md:9 | step |
| I328 | Choose checks and review depth from consequences and uncertainty. | archived/workflow/workflow-references-run-design.md:10 | rule |
| I329 | Apply `design-for-verification` to observable targets. | archived/workflow/workflow-references-run-design.md:10-11 | routing |
| I330 | Divide work into independently verifiable units. | archived/workflow/workflow-references-run-design.md:15 | step |
| I331 | Resolve the riskiest unknowns first. | archived/workflow/workflow-references-run-design.md:15 | step |
| I332 | Establish observation tools. | archived/workflow/workflow-references-run-design.md:16 | step |
| I333 | Establish a pre-change baseline. | archived/workflow/workflow-references-run-design.md:16 | step |
| I334 | Reuse project checks. | archived/workflow/workflow-references-run-design.md:16 | qualifier |
| I335 | Use `build-the-lever` for missing reusable tooling. | archived/workflow/workflow-references-run-design.md:16-17 | routing |
| I336 | Use `to-task` for assigned work decomposition. | archived/workflow/workflow-references-run-design.md:18 | routing |
| I337 | After Task scope is drafted, propose `to-spec` for consequential module behavior contracts. | archived/workflow/workflow-references-run-design.md:19-21 | qualifier |
| I338 | After Task scope is drafted, propose `arena` for competing designs worth comparing. | archived/workflow/workflow-references-run-design.md:19-22 | qualifier |
| I339 | Name each phase's inputs. | archived/workflow/workflow-references-run-design.md:23 | step |
| I340 | Name each phase's write scope. | archived/workflow/workflow-references-run-design.md:23 | step |
| I341 | Name each phase's executable steps. | archived/workflow/workflow-references-run-design.md:23 | step |
| I342 | Name each phase's expected results. | archived/workflow/workflow-references-run-design.md:23 | step |
| I343 | Name each phase's evidence. | archived/workflow/workflow-references-run-design.md:23 | step |
| I344 | Name each phase's checker. | archived/workflow/workflow-references-run-design.md:23 | step |
| I345 | Return a durable phase outline for the assigned record owner when continuation needs it. | archived/workflow/workflow-references-run-design.md:24 | qualifier |
| I346 | Write Task prose only when assigned. | archived/workflow/workflow-references-run-design.md:25 | qualifier |
| I347 | Specify parallel assignments. | archived/workflow/workflow-references-run-design.md:25 | step |
| I348 | Specify write boundaries. | archived/workflow/workflow-references-run-design.md:25 | step |
| I349 | Propose `execute-task` for functional slices. | archived/workflow/workflow-references-run-design.md:29 | routing |
| I350 | Propose `hillclimb` for sustained tuning. | archived/workflow/workflow-references-run-design.md:29-30 | routing |
| I351 | For empirical unknowns, specify the smallest discriminating experiment. | archived/workflow/workflow-references-run-design.md:31 | qualifier |
| I352 | For empirical unknowns, specify the experiment's keep or reject check. | archived/workflow/workflow-references-run-design.md:31 | qualifier |
| I353 | Require acceptance gates for each work unit before consumers proceed. | archived/workflow/workflow-references-run-design.md:32 | rule |
| I354 | Use `review` for consequential results. | archived/workflow/workflow-references-run-design.md:32-33 | qualifier |
| I355 | Specify final checking against the original predicate on the assembled artifact. | archived/workflow/workflow-references-run-design.md:33-34 | step |
| I356 | Return the phase design to the coordinator. | archived/workflow/workflow-references-run-design.md:35 | step |
| I357 | Do not dispatch workers. | archived/workflow/workflow-references-run-design.md:35 | exception |
| I358 | Do not execute composite procedures. | archived/workflow/workflow-references-run-design.md:35 | exception |
| I359 | Propose record owners for material decisions in Plans, Specs, and Tasks. | archived/workflow/workflow-references-run-design.md:39 | step |
| I360 | Propose record owners for evidence in Plans, Specs, and Tasks. | archived/workflow/workflow-references-run-design.md:39 | step |
| I361 | Link substantial supporting material in `workflow/reference/` within the assigned write scope. | archived/workflow/workflow-references-run-design.md:40 | qualifier |
| I362 | Apply `keep-intent-aligned` to changed commitments. | archived/workflow/workflow-references-run-design.md:41-42 | qualifier |
| I363 | Apply `encode-lessons-in-structure` to recurring corrections. | archived/workflow/workflow-references-run-design.md:42-43 | qualifier |
| I364 | Return phases and rationale for rigor. | archived/workflow/workflow-references-run-design.md:44 | step |
| I365 | Return evidence locations and open decisions. | archived/workflow/workflow-references-run-design.md:44 | step |
| I366 | Agent names identify owners of bounded phase slices. | archived/workflow/workflow-references-agents.md:3 | definition |
| I367 | Playbooks assign phase inputs, permitted work, outputs, and gates. | archived/workflow/workflow-references-agents.md:3-4 | definition |
| I368 | Specialist skills supply methods without named-agent assignments. | archived/workflow/workflow-references-agents.md:4 | definition |
| I369 | Keep staffing in this layer. | archived/workflow/workflow-references-agents.md:5 | rule |
| I370 | Use owner name `agent:spec-checker`. | archived/workflow/workflow-references-agents.md:9 | example |
| I371 | Use scoped assignment name `agent:spec-checker#payments`. | archived/workflow/workflow-references-agents.md:9 | example |
| I372 | Keep the owner name stable. | archived/workflow/workflow-references-agents.md:10 | rule |
| I373 | Add a scope suffix only to distinguish multiple assignments. | archived/workflow/workflow-references-agents.md:10 | qualifier |
| I374 | Setup configures role and model preferences. | archived/workflow/workflow-references-agents.md:11 | definition |
| I375 | The coordinator binds needed phases to workers and limits when work is known. | archived/workflow/workflow-references-agents.md:11-12 | qualifier |
| I376 | Record runtime IDs separately. | archived/workflow/workflow-references-agents.md:12 | rule |
| I377 | Names are not custom agent prompts. | archived/workflow/workflow-references-agents.md:12 | definition |
| I378 | Reuse a worker across compatible phases explicitly. | archived/workflow/workflow-references-agents.md:13 | qualifier |
| I379 | Required independent checking uses a worker different from the artifact's authors. | archived/workflow/workflow-references-agents.md:13-14 | qualifier |
| I380 | An owner may use several skills within its assigned slice. | archived/workflow/workflow-references-agents.md:14 | qualifier |
| I381 | Auto-mode owns the conversation and selects the playbook. | archived/workflow/workflow-references-agents.md:15 | rule |
| I382 | Auto-mode may perform bounded work directly when capable. | archived/workflow/workflow-references-agents.md:15-16 | qualifier |
| I383 | Use a playbook owner or phase workers when work benefits from delegation. | archived/workflow/workflow-references-agents.md:16 | qualifier |
| I384 | A composite method does not require another manager. | archived/workflow/workflow-references-agents.md:17 | exception |
| I385 | Select phases from the requested outcome and valid evidence. | archived/workflow/workflow-references-agents.md:19 | rule |
| I386 | Pass each worker only its phase contract and relevant methods. | archived/workflow/workflow-references-agents.md:19-20 | rule |
| I387 | Use `workflow-configuration` for agent names, roles, and model defaults. | archived/workflow/workflow-references-agents.md:22 | routing |
| I388 | Keep phase composition in this layer and in playbooks. | archived/workflow/workflow-references-agents.md:22-23 | rule |
| I389 | Pass workers only their assigned phase and relevant methods. | archived/workflow/workflow-references-agents.md:23-24 | rule |
| I390 | Use conditional method assignments only when the selected playbook calls the method and its phase applies. | archived/workflow/workflow-references-agents.md:28 | qualifier |
| I391 | The method owns its coverage rules. | archived/workflow/workflow-references-agents.md:28-29 | definition |
| I392 | Setup counts selected workers and explicit reuse. | archived/workflow/workflow-references-agents.md:29 | rule |
| I393 | For How exploration, assign `agent:source-investigator`. | archived/workflow/workflow-references-agents.md:31-32 | routing |
| I394 | For How requested explanations, assign `agent:explainer`. | archived/workflow/workflow-references-agents.md:31-32 | routing |
| I395 | For Why evidence, assign `agent:source-investigator`. | archived/workflow/workflow-references-agents.md:33 | routing |
| I396 | For Why synthesis, assign `agent:evidence-synthesizer`. | archived/workflow/workflow-references-agents.md:33 | routing |
| I397 | For To Spec, `agent:spec-author` owns intake and shared edits. | archived/workflow/workflow-references-agents.md:34-35 | routing |
| I398 | For To Spec, `agent:impact-investigator` investigates. | archived/workflow/workflow-references-agents.md:35 | routing |
| I399 | For To Spec, `agent:verification-designer` develops test obligations when needed. | archived/workflow/workflow-references-agents.md:35-36 | qualifier |
| I400 | For To Spec, `agent:spec-checker` checks behavior contracts. | archived/workflow/workflow-references-agents.md:36 | routing |
| I401 | Correctness and composition designers contribute optional implementation-design findings when assigned. | archived/workflow/workflow-references-agents.md:36-37 | qualifier |
| I402 | For Execute Task, `agent:task-designer` establishes readiness. | archived/workflow/workflow-references-agents.md:38 | routing |
| I403 | For Execute Task, `agent:implementer` builds. | archived/workflow/workflow-references-agents.md:38-39 | routing |
| I404 | For Execute Task, `agent:integrator` assembles when needed. | archived/workflow/workflow-references-agents.md:39 | qualifier |
| I405 | For Execute Task, `agent:runtime-operator` supplies missing runtime proof. | archived/workflow/workflow-references-agents.md:39 | qualifier |
| I406 | For Execute Task, `agent:acceptance-checker` judges claims. | archived/workflow/workflow-references-agents.md:39-40 | routing |
| I407 | For Execute Task, `agent:record-writer` records results. | archived/workflow/workflow-references-agents.md:40 | routing |
| I408 | For Review, `agent:workflow-coordinator` fixes scope. | archived/workflow/workflow-references-agents.md:41 | routing |
| I409 | For Review, `agent:code-reviewer` challenges. | archived/workflow/workflow-references-agents.md:41-42 | routing |
| I410 | For Review, `agent:review-lead` resolves findings and returns the verdict. | archived/workflow/workflow-references-agents.md:42 | routing |
| I411 | For Arena, `agent:task-designer` frames. | archived/workflow/workflow-references-agents.md:43-44 | routing |
| I412 | For Arena, `agent:candidate` produces alternatives. | archived/workflow/workflow-references-agents.md:44 | routing |
| I413 | For Arena, `agent:arena-judge` scores. | archived/workflow/workflow-references-agents.md:44 | routing |
| I414 | For Arena, `agent:integrator` combines. | archived/workflow/workflow-references-agents.md:44 | routing |
| I415 | For Arena, `agent:acceptance-checker` checks. | archived/workflow/workflow-references-agents.md:44-45 | routing |
| I416 | For Arena, `agent:record-writer` records. | archived/workflow/workflow-references-agents.md:45 | routing |
| I417 | For Reflect, `agent:reflection-judgment-reviewer`, `agent:reflection-tooling-reviewer`, and `agent:reflection-divergent-reviewer` inspect. | archived/workflow/workflow-references-agents.md:46-47 | routing |
| I418 | For Reflect, `agent:evidence-synthesizer` reconciles. | archived/workflow/workflow-references-agents.md:47-48 | routing |
| I419 | For Reflect, `agent:learning-analyst` develops missing models. | archived/workflow/workflow-references-agents.md:48 | qualifier |
| I420 | For Reflect, `agent:acceptance-checker` checks guidance. | archived/workflow/workflow-references-agents.md:48-49 | routing |
| I421 | For Reflect, `agent:skill-author` applies authorized edits. | archived/workflow/workflow-references-agents.md:49 | qualifier |
| I422 | For Eval, `agent:evaluation-designer` frames. | archived/workflow/workflow-references-agents.md:50 | routing |
| I423 | For Eval, `agent:setup-owner` establishes isolation. | archived/workflow/workflow-references-agents.md:50-51 | routing |
| I424 | For Eval, ordinary task owners run trials. | archived/workflow/workflow-references-agents.md:51 | routing |
| I425 | For Eval, `agent:evaluation-judge` scores. | archived/workflow/workflow-references-agents.md:51 | routing |
| I426 | For Eval, `agent:acceptance-checker` checks outcomes. | archived/workflow/workflow-references-agents.md:51-52 | routing |
| I427 | For Eval, `agent:evidence-synthesizer` recommends. | archived/workflow/workflow-references-agents.md:52 | routing |
| I428 | For Eval, `agent:record-writer` records. | archived/workflow/workflow-references-agents.md:52 | routing |
| I429 | For Eval, `agent:resource-operator` cleans up. | archived/workflow/workflow-references-agents.md:53 | routing |