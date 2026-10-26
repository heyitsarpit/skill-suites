# Inventory: policy-delegation

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Apply when composing workflows, delegating methods, or writing multi-role instructions. | suites/workflow/policy-delegation/SKILL.md:3-5 | qualifier |
| I2 | The coordinator dispatches work. | suites/workflow/policy-delegation/SKILL.md:14 | definition |
| I3 | The coordinator monitors work. | suites/workflow/policy-delegation/SKILL.md:14 | definition |
| I4 | The coordinator routes failures. | suites/workflow/policy-delegation/SKILL.md:14 | definition |
| I5 | The coordinator advances gates. | suites/workflow/policy-delegation/SKILL.md:14 | definition |
| I6 | Authors and executors produce artifacts. | suites/workflow/policy-delegation/SKILL.md:15 | definition |
| I7 | The integrator combines outputs. | suites/workflow/policy-delegation/SKILL.md:15 | definition |
| I8 | The record writer updates records. | suites/workflow/policy-delegation/SKILL.md:15 | definition |
| I9 | The checker judges artifacts and evidence. | suites/workflow/policy-delegation/SKILL.md:16 | definition |
| I10 | The checker returns findings. | suites/workflow/policy-delegation/SKILL.md:16 | definition |
| I11 | Authors repair artifacts. | suites/workflow/policy-delegation/SKILL.md:16 | rule |
| I12 | Checkers do not edit reviewed artifacts. | suites/workflow/policy-delegation/SKILL.md:17 | rule |
| I13 | Checkers do not weaken expectations. | suites/workflow/policy-delegation/SKILL.md:17 | rule |
| I14 | Keep required checking independent of authors. | suites/workflow/policy-delegation/SKILL.md:18 | rule |
| I15 | Assign each needed duty. | suites/workflow/policy-delegation/SKILL.md:19 | rule |
| I16 | Reuse compatible roles explicitly. | suites/workflow/policy-delegation/SKILL.md:19 | rule |
| I17 | Coordinators may also do specialist work when directly using a method. | suites/workflow/policy-delegation/SKILL.md:19-20 | qualifier |
| I18 | In Workflow, the coordinator may run the playbook and coordinate composite procedures with bounded workers. | suites/workflow/policy-delegation/SKILL.md:21-22 | qualifier |
| I19 | In Workflow, do not add another manager per method. | suites/workflow/policy-delegation/SKILL.md:21-22 | rule |
| I20 | Use harness tools to dispatch actual workers. | suites/workflow/policy-delegation/SKILL.md:23 | rule |
| I21 | Role labels alone do not assign work. | suites/workflow/policy-delegation/SKILL.md:23 | qualifier |
| I22 | Serialize checks that clean or rebuild the same output, or isolate their outputs. | suites/workflow/policy-delegation/SKILL.md:24 | rule |
| I23 | Resolve commands from the assigned absolute checkout. | suites/workflow/policy-delegation/SKILL.md:28 | rule |
| I24 | Resolve project inputs from the assigned absolute checkout. | suites/workflow/policy-delegation/SKILL.md:28 | rule |
| I25 | Resolve installed methods from the assigned absolute checkout. | suites/workflow/policy-delegation/SKILL.md:28 | rule |
| I26 | Check that checkout before declaring an input missing. | suites/workflow/policy-delegation/SKILL.md:29 | step |
| I27 | Check that checkout before choosing a fallback. | suites/workflow/policy-delegation/SKILL.md:29 | step |
| I28 | The coordinator reads the scenario playbook. | suites/workflow/policy-delegation/SKILL.md:30 | rule |
| I29 | The coordinator invokes relevant composite procedures. | suites/workflow/policy-delegation/SKILL.md:30 | rule |
| I30 | Specialists invoke assigned skills by registered name. | suites/workflow/policy-delegation/SKILL.md:30-31 | rule |
| I31 | Each skill selects its own references. | suites/workflow/policy-delegation/SKILL.md:31 | definition |
| I32 | Never hand specialists a coordination entrypoint. | suites/workflow/policy-delegation/SKILL.md:31-32 | rule |
| I33 | Never hand specialists another skill's internal files. | suites/workflow/policy-delegation/SKILL.md:31-32 | rule |
| I34 | If a worker cannot discover an assigned skill, report the capability gap. | suites/workflow/policy-delegation/SKILL.md:32-33 | exception |
| I35 | If a worker cannot load an assigned skill, report the capability gap. | suites/workflow/policy-delegation/SKILL.md:32-33 | exception |
| I36 | Follow named skills within the assigned phase. | suites/workflow/policy-delegation/SKILL.md:34 | rule |
| I37 | Follow applicable dependent methods within the assigned phase. | suites/workflow/policy-delegation/SKILL.md:34 | rule |
| I38 | Conditional invocation is required when its trigger applies. | suites/workflow/policy-delegation/SKILL.md:35 | qualifier |
| I39 | Reuse already loaded instructions. | suites/workflow/policy-delegation/SKILL.md:35 | rule |
| I40 | Each method owns dependency selection. | suites/workflow/policy-delegation/SKILL.md:36 | definition |
| I41 | Playbooks need not enumerate a method's dependent skills. | suites/workflow/policy-delegation/SKILL.md:36 | exception |
| I42 | Load dependencies as their triggers arise. | suites/workflow/policy-delegation/SKILL.md:37 | step |
| I43 | Do not load the whole dependency graph in advance. | suites/workflow/policy-delegation/SKILL.md:37 | rule |
| I44 | For review, apply relevant criteria. | suites/workflow/policy-delegation/SKILL.md:38 | qualifier |
| I45 | For review, do not execute authoring phases outside the assignment. | suites/workflow/policy-delegation/SKILL.md:38-39 | qualifier |
| I46 | For review, do not execute implementation phases outside the assignment. | suites/workflow/policy-delegation/SKILL.md:38-39 | qualifier |
| I47 | For review, do not execute experiment phases outside the assignment. | suites/workflow/policy-delegation/SKILL.md:38-39 | qualifier |
| I48 | Start specialists with fresh context. | suites/workflow/policy-delegation/SKILL.md:40 | rule |
| I49 | In Codex, set `fork_turns: none`. | suites/workflow/policy-delegation/SKILL.md:40 | qualifier |
| I50 | Supply a complete bounded brief. | suites/workflow/policy-delegation/SKILL.md:41 | rule |
| I51 | Do not inherit the coordinator's conversation when briefing specialists. | suites/workflow/policy-delegation/SKILL.md:41 | rule |
| I52 | Brief each role with its objective. | suites/workflow/policy-delegation/SKILL.md:42 | rule |
| I53 | Brief each role with its phase. | suites/workflow/policy-delegation/SKILL.md:42 | rule |
| I54 | Brief each role with its inputs. | suites/workflow/policy-delegation/SKILL.md:42 | rule |
| I55 | Brief each role with its decisions. | suites/workflow/policy-delegation/SKILL.md:42 | rule |
| I56 | Brief each role with its rationale. | suites/workflow/policy-delegation/SKILL.md:42 | rule |
| I57 | Brief each role with its scope. | suites/workflow/policy-delegation/SKILL.md:42 | rule |
| I58 | Brief each role with its checks. | suites/workflow/policy-delegation/SKILL.md:42 | rule |
| I59 | Brief each role with its budget. | suites/workflow/policy-delegation/SKILL.md:42 | rule |
| I60 | Brief each role with its return shape. | suites/workflow/policy-delegation/SKILL.md:42 | rule |
| I61 | Include relevant principles in the brief. | suites/workflow/policy-delegation/SKILL.md:43 | rule |
| I62 | Include relevant dependencies in the brief. | suites/workflow/policy-delegation/SKILL.md:43 | rule |
| I63 | Include unresolved questions in the brief. | suites/workflow/policy-delegation/SKILL.md:43 | rule |
| I64 | Use `setup-workflow` for project tools and model preferences. | suites/workflow/policy-delegation/SKILL.md:44 | routing |
| I65 | The selected playbook supplies assignments and limits. | suites/workflow/policy-delegation/SKILL.md:45-46 | definition |
| I66 | Planning/design supplies commitments and checks. | suites/workflow/policy-delegation/SKILL.md:46 | definition |
| I67 | Leaves retain local guards. | suites/workflow/policy-delegation/SKILL.md:46-47 | rule |
| I68 | The checker inspects artifacts and evidence. | suites/workflow/policy-delegation/SKILL.md:51 | rule |
| I69 | The checker returns scope. | suites/workflow/policy-delegation/SKILL.md:51-52 | rule |
| I70 | The checker returns revision. | suites/workflow/policy-delegation/SKILL.md:51-52 | rule |
| I71 | The checker returns conditions. | suites/workflow/policy-delegation/SKILL.md:51-52 | rule |
| I72 | The checker returns verdict. | suites/workflow/policy-delegation/SKILL.md:51-52 | rule |
| I73 | The checker returns gaps. | suites/workflow/policy-delegation/SKILL.md:51-52 | rule |
| I74 | The checker returns evidence locations. | suites/workflow/policy-delegation/SKILL.md:51-52 | rule |
| I75 | Challenge omitted applicable methods. | suites/workflow/policy-delegation/SKILL.md:53 | rule |
| I76 | Challenge application of the chosen methods. | suites/workflow/policy-delegation/SKILL.md:53 | rule |
| I77 | The coordinator checks receipt identity. | suites/workflow/policy-delegation/SKILL.md:54 | rule |
| I78 | The coordinator checks receipt currency. | suites/workflow/policy-delegation/SKILL.md:54 | rule |
| I79 | Advance only on required passing verdicts. | suites/workflow/policy-delegation/SKILL.md:54 | qualifier |
| I80 | Check combined artifacts after integration. | suites/workflow/policy-delegation/SKILL.md:55 | step |
| I81 | Self-checks do not satisfy required independent gates. | suites/workflow/policy-delegation/SKILL.md:55 | qualifier |
| I82 | Relay product questions through the conversation owner. | suites/workflow/policy-delegation/SKILL.md:56 | routing |
| I83 | Return answers to the assigned writer. | suites/workflow/policy-delegation/SKILL.md:56 | routing |
| I84 | At the endpoint, stop new dispatch. | suites/workflow/policy-delegation/SKILL.md:60 | qualifier |
| I85 | At the budget, stop new dispatch. | suites/workflow/policy-delegation/SKILL.md:60 | qualifier |
| I86 | At a hold, stop new dispatch. | suites/workflow/policy-delegation/SKILL.md:60 | qualifier |
| I87 | At the endpoint, budget, or hold, reconcile owned workers. | suites/workflow/policy-delegation/SKILL.md:60 | step |
| I88 | At the endpoint, budget, or hold, reconcile wakeups. | suites/workflow/policy-delegation/SKILL.md:60 | step |
| I89 | Stop workers before returning unless their continued ownership is explicitly handed off. | suites/workflow/policy-delegation/SKILL.md:61 | exception |
| I90 | Report unstopped resources honestly. | suites/workflow/policy-delegation/SKILL.md:62 | rule |
| I91 | Return actual state. | suites/workflow/policy-delegation/SKILL.md:62-63 | rule |
| I92 | Return retained evidence. | suites/workflow/policy-delegation/SKILL.md:62-63 | rule |
| I93 | Return a recoverable checkpoint for unfinished work. | suites/workflow/policy-delegation/SKILL.md:62-63 | qualifier |
| I94 | A pause is not completion. | suites/workflow/policy-delegation/SKILL.md:63 | qualifier |
| I95 | Return tool failures to Setup/coordinator. | suites/workflow/policy-delegation/SKILL.md:67-70 | routing |
| I96 | Return model failures to Setup/coordinator. | suites/workflow/policy-delegation/SKILL.md:67-70 | routing |
| I97 | Return delegation failures to Setup/coordinator. | suites/workflow/policy-delegation/SKILL.md:67-70 | routing |
| I98 | Return product defects to the Executor. | suites/workflow/policy-delegation/SKILL.md:70 | routing |
| I99 | Return contract gaps to the Designer. | suites/workflow/policy-delegation/SKILL.md:71 | routing |
| I100 | Return evidence gaps to the Checker/runtime operator. | suites/workflow/policy-delegation/SKILL.md:72 | routing |
| I101 | Return authority conflicts to the Conversation owner. | suites/workflow/policy-delegation/SKILL.md:73 | routing |
| I102 | Return objective conflicts to the Conversation owner. | suites/workflow/policy-delegation/SKILL.md:73 | routing |
| I103 | Leaves report broken prerequisites. | suites/workflow/policy-delegation/SKILL.md:75 | rule |
| I104 | Reopen only decisions invalidated by findings. | suites/workflow/policy-delegation/SKILL.md:75 | qualifier |
| I105 | Direct invocation binds a specialist role. | suites/workflow/policy-delegation/SKILL.md:79 | definition |
| I106 | Direct invocation binds scope. | suites/workflow/policy-delegation/SKILL.md:79 | definition |
| I107 | Direct invocation binds inputs. | suites/workflow/policy-delegation/SKILL.md:79 | definition |
| I108 | Direct invocation binds an endpoint. | suites/workflow/policy-delegation/SKILL.md:79 | definition |
| I109 | Establish missing prerequisites through narrow setup. | suites/workflow/policy-delegation/SKILL.md:79-80 | step |
| I110 | Conversational skills need no role declaration. | suites/workflow/policy-delegation/SKILL.md:80 | exception |
| I111 | Select permitted serial execution or reduced staffing upstream. | suites/workflow/policy-delegation/SKILL.md:81 | step |
| I112 | Report lost independence. | suites/workflow/policy-delegation/SKILL.md:81-82 | rule |
| I113 | Required independent gates remain blocked when independence is lost. | suites/workflow/policy-delegation/SKILL.md:82 | qualifier |
| I114 | Omit irrelevant phases. | suites/workflow/policy-delegation/SKILL.md:83 | exception |
| I115 | Reuse valid evidence. | suites/workflow/policy-delegation/SKILL.md:83 | rule |
| I116 | Keep fallback policy here, not in every leaf. | suites/workflow/policy-delegation/SKILL.md:83 | rule |
| I117 | The archived `orchestrate` package's content is described as verbatim content. | suites/workflow/policy-delegation/SKILL.md:85-87 | definition |
| I118 | The package is to receive a later rewrite that integrates it. | suites/workflow/policy-delegation/SKILL.md:87 | qualifier |
| I119 | Fan out N workers over separate slices or a declared race. | suites/workflow/policy-delegation/SKILL.md:91 | step |
| I120 | Assign author duties. | suites/workflow/policy-delegation/SKILL.md:91-92 | step |
| I121 | Assign checker duties. | suites/workflow/policy-delegation/SKILL.md:91-92 | step |
| I122 | Assign integration duties. | suites/workflow/policy-delegation/SKILL.md:91-92 | step |
| I123 | Assign record duties. | suites/workflow/policy-delegation/SKILL.md:91-92 | step |
| I124 | Consume current worker results. | suites/workflow/policy-delegation/SKILL.md:92 | step |
| I125 | The coordinator owns dispatch. | suites/workflow/policy-delegation/SKILL.md:92-93 | definition |
| I126 | The coordinator owns dependencies. | suites/workflow/policy-delegation/SKILL.md:92-93 | definition |
| I127 | The coordinator owns limits. | suites/workflow/policy-delegation/SKILL.md:92-93 | definition |
| I128 | The coordinator owns worker lifecycle. | suites/workflow/policy-delegation/SKILL.md:92-93 | definition |
| I129 | The coordinator owns gate progression. | suites/workflow/policy-delegation/SKILL.md:92-93 | definition |
| I130 | Apply `policy-delegation`. | suites/workflow/policy-delegation/SKILL.md:93 | routing |
| I131 | For a briefing-only assignment, read the worker brief. | suites/workflow/policy-delegation/SKILL.md:95-96 | qualifier |
| I132 | For a briefing-only assignment, return the requested brief or guidance. | suites/workflow/policy-delegation/SKILL.md:96 | qualifier |
| I133 | For a briefing-only assignment, do not enter the dispatch procedure below. | suites/workflow/policy-delegation/SKILL.md:96 | qualifier |
| I134 | For an explicit pause, use the checkpoint procedure. | suites/workflow/policy-delegation/SKILL.md:97 | qualifier |
| I135 | For a required handoff, use the checkpoint procedure. | suites/workflow/policy-delegation/SKILL.md:97 | qualifier |
| I136 | For a guidance-only assignment, follow only the requested method. | suites/workflow/policy-delegation/SKILL.md:98 | qualifier |
| I137 | For a guidance-only assignment, return. | suites/workflow/policy-delegation/SKILL.md:98 | qualifier |
| I138 | For a checkpoint-only assignment, follow only the requested method. | suites/workflow/policy-delegation/SKILL.md:98 | qualifier |
| I139 | For a checkpoint-only assignment, return. | suites/workflow/policy-delegation/SKILL.md:98 | qualifier |
| I140 | Do not dispatch workers for a request to explain briefing guidance. | suites/workflow/policy-delegation/SKILL.md:99 | qualifier |
| I141 | Do not dispatch workers for a request to explain phase guidance. | suites/workflow/policy-delegation/SKILL.md:99 | qualifier |
| I142 | Consume authorized assignments. | suites/workflow/policy-delegation/SKILL.md:100 | qualifier |
| I143 | Consume prepared assignments. | suites/workflow/policy-delegation/SKILL.md:100 | qualifier |
| I144 | This method does not select a larger work program. | suites/workflow/policy-delegation/SKILL.md:100-101 | rule |
| I145 | This method does not start unrequested preparation. | suites/workflow/policy-delegation/SKILL.md:100-101 | rule |
| I146 | State the done predicate. | suites/workflow/policy-delegation/SKILL.md:105 | step |
| I147 | State the returned artifact or report. | suites/workflow/policy-delegation/SKILL.md:105 | step |
| I148 | State the scope. | suites/workflow/policy-delegation/SKILL.md:105 | step |
| I149 | State the run budget. | suites/workflow/policy-delegation/SKILL.md:105 | step |
| I150 | State the stopping condition. | suites/workflow/policy-delegation/SKILL.md:105 | step |
| I151 | Read current Plans. | suites/workflow/policy-delegation/SKILL.md:106 | step |
| I152 | Read current Tasks. | suites/workflow/policy-delegation/SKILL.md:106 | step |
| I153 | Read current Specs. | suites/workflow/policy-delegation/SKILL.md:106 | step |
| I154 | Read Git state. | suites/workflow/policy-delegation/SKILL.md:106 | step |
| I155 | Read linked supporting evidence. | suites/workflow/policy-delegation/SKILL.md:106 | step |
| I156 | Report missing decomposition before dependent dispatch. | suites/workflow/policy-delegation/SKILL.md:107 | qualifier |
| I157 | Report missing acceptance before dependent dispatch. | suites/workflow/policy-delegation/SKILL.md:107 | qualifier |
| I158 | Choose slices, a race, or both. | suites/workflow/policy-delegation/SKILL.md:108 | step |
| I159 | For a race, declare first verified pass before dispatch or rank all before dispatch. | suites/workflow/policy-delegation/SKILL.md:108-109 | qualifier |
| I160 | First pass fits only when one worker can satisfy the whole outcome. | suites/workflow/policy-delegation/SKILL.md:109 | threshold |
| I161 | Use `arena` when candidate synthesis is requested. | suites/workflow/policy-delegation/SKILL.md:109 | qualifier |
| I162 | Use `setup-workflow` for the routing table. | suites/workflow/policy-delegation/SKILL.md:110 | routing |
| I163 | Request narrow setup for missing model configuration. | suites/workflow/policy-delegation/SKILL.md:110-111 | qualifier |
| I164 | Request narrow setup for missing tool configuration. | suites/workflow/policy-delegation/SKILL.md:110-111 | qualifier |
| I165 | Bind the assigned role to its exact model. | suites/workflow/policy-delegation/SKILL.md:111-112 | step |
| I166 | Bind the assigned role to its reasoning effort. | suites/workflow/policy-delegation/SKILL.md:111-112 | step |
| I167 | Preserve explicit overrides. | suites/workflow/policy-delegation/SKILL.md:112 | rule |
| I168 | Instantiate only needed phases. | suites/workflow/policy-delegation/SKILL.md:113 | qualifier |
| I169 | Preserve valid evidence. | suites/workflow/policy-delegation/SKILL.md:113 | rule |
| I170 | Preserve declared worker reuse. | suites/workflow/policy-delegation/SKILL.md:113 | rule |
| I171 | Derive the parent from the selected work. | suites/workflow/policy-delegation/SKILL.md:114 | step |
| I172 | Derive scope from the selected work. | suites/workflow/policy-delegation/SKILL.md:114 | step |
| I173 | Derive limits from the selected work. | suites/workflow/policy-delegation/SKILL.md:114 | step |
| I174 | Derive the return boundary from the selected work. | suites/workflow/policy-delegation/SKILL.md:114 | step |
| I175 | Resolve budgets before dispatch. | suites/workflow/policy-delegation/SKILL.md:114-115 | step |
| I176 | Include nested teams in the same allowance. | suites/workflow/policy-delegation/SKILL.md:115-116 | rule |
| I177 | Recheck required independence. | suites/workflow/policy-delegation/SKILL.md:116 | step |
| I178 | Select ready slices with resolved prerequisites. | suites/workflow/policy-delegation/SKILL.md:117 | qualifier |
| I179 | Assign separate checkouts or disjoint write paths. | suites/workflow/policy-delegation/SKILL.md:117-118 | step |
| I180 | Name the integration base. | suites/workflow/policy-delegation/SKILL.md:118 | step |
| I181 | Preserve dirty work. | suites/workflow/policy-delegation/SKILL.md:118 | rule |
| I182 | One owner controls shared runtimes. | suites/workflow/policy-delegation/SKILL.md:118-119 | rule |
| I183 | One owner controls shared writes. | suites/workflow/policy-delegation/SKILL.md:118-119 | rule |
| I184 | Include checker build outputs in write scopes. | suites/workflow/policy-delegation/SKILL.md:119 | rule |
| I185 | Give each worker the standalone brief. | suites/workflow/policy-delegation/SKILL.md:120 | step |
| I186 | Give implementation workers the installed lint reference (`setup-workflow`). | suites/workflow/policy-delegation/SKILL.md:120-121 | qualifier |
| I187 | For a novel workflow, complete one representative slice before expanding dispatch. | suites/workflow/policy-delegation/SKILL.md:121-123 | qualifier |
| I188 | For a novel workflow, obtain its checker's passing verdict before expanding dispatch. | suites/workflow/policy-delegation/SKILL.md:121-123 | qualifier |
| I189 | Fix pilot findings before scaling. | suites/workflow/policy-delegation/SKILL.md:123 | qualifier |
| I190 | Recheck pilot findings before scaling. | suites/workflow/policy-delegation/SKILL.md:123 | qualifier |
| I191 | Dispatch ready workers concurrently within the chosen limit. | suites/workflow/policy-delegation/SKILL.md:127 | step |
| I192 | Recompute readiness as prerequisites finish. | suites/workflow/policy-delegation/SKILL.md:128 | step |
| I193 | A failed prerequisite blocks its consumers. | suites/workflow/policy-delegation/SKILL.md:128 | qualifier |
| I194 | Add sub-coordinators only when needed to manage the work. | suites/workflow/policy-delegation/SKILL.md:128-129 | qualifier |
| I195 | Continue independent work when another branch is blocked. | suites/workflow/policy-delegation/SKILL.md:129 | qualifier |
| I196 | Use `execute-task` for implementation. | suites/workflow/policy-delegation/SKILL.md:131 | routing |
| I197 | Use `review` for independent implementation review. | suites/workflow/policy-delegation/SKILL.md:131-132 | routing |
| I198 | State specialist coverage limits. | suites/workflow/policy-delegation/SKILL.md:132 | rule |
| I199 | A small slice may use an adequate executable check. | suites/workflow/policy-delegation/SKILL.md:132-133 | exception |
| I200 | Keep bulk logs in accessible artifacts. | suites/workflow/policy-delegation/SKILL.md:135-136 | rule |
| I201 | Keep captures in accessible artifacts. | suites/workflow/policy-delegation/SKILL.md:135-136 | rule |
| I202 | Keep large documents in accessible artifacts. | suites/workflow/policy-delegation/SKILL.md:135-136 | rule |
| I203 | Assign bounded inspection when useful. | suites/workflow/policy-delegation/SKILL.md:136 | qualifier |
| I204 | Require cited findings from bounded inspection. | suites/workflow/policy-delegation/SKILL.md:136-137 | qualifier |
| I205 | Require evidence paths rather than raw dumps from bounded inspection. | suites/workflow/policy-delegation/SKILL.md:136-137 | qualifier |
| I206 | Assign substantive evidence inspection to the checker. | suites/workflow/policy-delegation/SKILL.md:138 | rule |
| I207 | The checker's verdict must cover the real artifact. | suites/workflow/policy-delegation/SKILL.md:138 | rule |
| I208 | Track each worker's slice. | suites/workflow/policy-delegation/SKILL.md:140 | rule |
| I209 | Track each worker's write scope. | suites/workflow/policy-delegation/SKILL.md:140 | rule |
| I210 | Track each worker's base. | suites/workflow/policy-delegation/SKILL.md:140 | rule |
| I211 | Track each worker's current attempt. | suites/workflow/policy-delegation/SKILL.md:140 | rule |
| I212 | Track each worker's status. | suites/workflow/policy-delegation/SKILL.md:140 | rule |
| I213 | Track each worker's returned evidence. | suites/workflow/policy-delegation/SKILL.md:140 | rule |
| I214 | Keep resumable state in the owning Tasks. | suites/workflow/policy-delegation/SKILL.md:141 | rule |
| I215 | Link bulky receipts under `workflow/reference/`. | suites/workflow/policy-delegation/SKILL.md:141 | rule |
| I216 | Probe liveness through supported read-only status or logs. | suites/workflow/policy-delegation/SKILL.md:142 | rule |
| I217 | Elapsed time alone does not prove a stall. | suites/workflow/policy-delegation/SKILL.md:142-143 | qualifier |
| I218 | Compare observed activity with the phase's expected progress before replacing a worker. | suites/workflow/policy-delegation/SKILL.md:144 | step |
| I219 | Cancel a stalled attempt before granting its write scope to a replacement, or isolate it before granting that scope. | suites/workflow/policy-delegation/SKILL.md:145 | step |
| I220 | Require `PASS`, `ISSUES`, or `BLOCKED` with evidence. | suites/workflow/policy-delegation/SKILL.md:147 | rule |
| I221 | Workers report every defect they can prove. | suites/workflow/policy-delegation/SKILL.md:147-148 | rule |
| I222 | Workers report changed paths. | suites/workflow/policy-delegation/SKILL.md:148 | rule |
| I223 | Workers report revision. | suites/workflow/policy-delegation/SKILL.md:148 | rule |
| I224 | Workers report checks and conditions. | suites/workflow/policy-delegation/SKILL.md:148 | rule |
| I225 | Workers report unresolved work. | suites/workflow/policy-delegation/SKILL.md:148 | rule |
| I226 | Record dropouts as coverage gaps. | suites/workflow/policy-delegation/SKILL.md:148 | rule |
| I227 | Send every required output to its checker. | suites/workflow/policy-delegation/SKILL.md:152 | step |
| I228 | Send acceptance to the checker. | suites/workflow/policy-delegation/SKILL.md:152 | step |
| I229 | Send the snapshot to the checker. | suites/workflow/policy-delegation/SKILL.md:152 | step |
| I230 | Send evidence conditions to the checker. | suites/workflow/policy-delegation/SKILL.md:152 | step |
| I231 | Check receipt presence. | suites/workflow/policy-delegation/SKILL.md:153 | step |
| I232 | Check assignment identity. | suites/workflow/policy-delegation/SKILL.md:153 | step |
| I233 | The checker verifies substantive claims. | suites/workflow/policy-delegation/SKILL.md:153-154 | rule |
| I234 | The checker verifies measurement conditions. | suites/workflow/policy-delegation/SKILL.md:154 | rule |
| I235 | The checker returns a current verdict. | suites/workflow/policy-delegation/SKILL.md:154 | rule |
| I236 | Request one corrected receipt for missing evidence. | suites/workflow/policy-delegation/SKILL.md:154-155 | threshold |
| I237 | A second miss remains a gap. | suites/workflow/policy-delegation/SKILL.md:155 | threshold |
| I238 | Apply the declared race rule to checked results. | suites/workflow/policy-delegation/SKILL.md:155 | step |
| I239 | Assign the integrator the verified inputs. | suites/workflow/policy-delegation/SKILL.md:157 | step |
| I240 | Assign the integrator the exact base. | suites/workflow/policy-delegation/SKILL.md:157 | step |
| I241 | Assign the integrator the strategy. | suites/workflow/policy-delegation/SKILL.md:157 | step |
| I242 | Assign the integrator the shared write scope. | suites/workflow/policy-delegation/SKILL.md:157 | step |
| I243 | The integrator owns assembly. | suites/workflow/policy-delegation/SKILL.md:157-158 | definition |
| I244 | The integrator owns conflicts. | suites/workflow/policy-delegation/SKILL.md:158 | definition |
| I245 | Workers do not rebase shared branches. | suites/workflow/policy-delegation/SKILL.md:158 | rule |
| I246 | Assign checks on assembled behavior. | suites/workflow/policy-delegation/SKILL.md:158-159 | step |
| I247 | Assign checks on affected contracts. | suites/workflow/policy-delegation/SKILL.md:159 | step |
| I248 | The coordinator releases consumers on current verdicts. | suites/workflow/policy-delegation/SKILL.md:159 | qualifier |
| I249 | Drain completion events between integration steps. | suites/workflow/policy-delegation/SKILL.md:161 | step |
| I250 | Reconcile late results against the current base. | suites/workflow/policy-delegation/SKILL.md:161 | step |
| I251 | Route a late artifact to its checker before releasing it. | suites/workflow/policy-delegation/SKILL.md:162 | step |
| I252 | Preserve a late artifact's scope identity. | suites/workflow/policy-delegation/SKILL.md:162 | rule |
| I253 | Preserve a late artifact's revision identity. | suites/workflow/policy-delegation/SKILL.md:162 | rule |
| I254 | After restart, recover Tasks before dispatching. | suites/workflow/policy-delegation/SKILL.md:163 | qualifier |
| I255 | After restart, recover branches before dispatching. | suites/workflow/policy-delegation/SKILL.md:163 | qualifier |
| I256 | After restart, recover receipts before dispatching. | suites/workflow/policy-delegation/SKILL.md:163 | qualifier |
| I257 | After restart, recover actual worker state before dispatching. | suites/workflow/policy-delegation/SKILL.md:163 | qualifier |
| I258 | Never assume a saved agent identifier still names a live worker. | suites/workflow/policy-delegation/SKILL.md:164 | rule |
| I259 | Before retrying failed work, obtain the diagnosed cause. | suites/workflow/policy-delegation/SKILL.md:166 | step |
| I260 | Before retrying failed work, obtain what the next attempt changes. | suites/workflow/policy-delegation/SKILL.md:166 | step |
| I261 | Stay within the run budget. | suites/workflow/policy-delegation/SKILL.md:167 | qualifier |
| I262 | Stop dispatch that would repeat a failed assumption. | suites/workflow/policy-delegation/SKILL.md:167 | rule |
| I263 | Account for every dispatched attempt as completed, failed, cancelled, or explicitly handed off. | suites/workflow/policy-delegation/SKILL.md:171 | rule |
| I264 | At terminal boundaries, stop owned workers before returning. | suites/workflow/policy-delegation/SKILL.md:172 | qualifier |
| I265 | At terminal boundaries, preserve only authorized handoffs. | suites/workflow/policy-delegation/SKILL.md:172 | qualifier |
| I266 | Return a compact result table. | suites/workflow/policy-delegation/SKILL.md:173 | rule |
| I267 | Return evidenced issues. | suites/workflow/policy-delegation/SKILL.md:173 | rule |
| I268 | Return checks. | suites/workflow/policy-delegation/SKILL.md:173 | rule |
| I269 | Return the integrated revision. | suites/workflow/policy-delegation/SKILL.md:173 | rule |
| I270 | Return gaps. | suites/workflow/policy-delegation/SKILL.md:173 | rule |
| I271 | Return dropouts. | suites/workflow/policy-delegation/SKILL.md:173 | rule |
| I272 | For a race, include the selection rule. | suites/workflow/policy-delegation/SKILL.md:174 | qualifier |
| I273 | For a race, include why the chosen result satisfies the selection rule. | suites/workflow/policy-delegation/SKILL.md:174 | qualifier |
| I274 | Do not paste raw dumps. | suites/workflow/policy-delegation/SKILL.md:174-175 | rule |
| I275 | Use `policy-records` when findings change recorded intent. | suites/workflow/policy-delegation/SKILL.md:177-178 | qualifier |
| I276 | Use `policy-records` when material work remains unresolved. | suites/workflow/policy-delegation/SKILL.md:178 | qualifier |
| I277 | Record material execution findings in the owning Task. | suites/workflow/policy-delegation/SKILL.md:178-179 | rule |
| I278 | Record evidence in the owning Task. | suites/workflow/policy-delegation/SKILL.md:178-179 | rule |
| I279 | After record edits, run `workflow format --write`. | suites/workflow/policy-delegation/SKILL.md:179 | step |
| I280 | After record edits, run `workflow check`. | suites/workflow/policy-delegation/SKILL.md:179 | step |
| I281 | After record edits, review the diff. | suites/workflow/policy-delegation/SKILL.md:179 | step |
| I282 | On continuation, check revisions before accepting delayed results. | suites/workflow/policy-delegation/SKILL.md:180 | qualifier |
| I283 | On continuation, check worker status before accepting delayed results. | suites/workflow/policy-delegation/SKILL.md:180 | qualifier |
| I284 | Clean up only owned resources. | suites/workflow/policy-delegation/SKILL.md:181 | qualifier |
| I285 | Merge only when authorized. | suites/workflow/policy-delegation/SKILL.md:181-182 | qualifier |
| I286 | Deploy only when authorized. | suites/workflow/policy-delegation/SKILL.md:181-182 | qualifier |
| I287 | Publish only when authorized. | suites/workflow/policy-delegation/SKILL.md:181-182 | qualifier |
| I288 | Start persistent monitoring only when authorized. | suites/workflow/policy-delegation/SKILL.md:181-182 | qualifier |
| I289 | Start each specialist with fresh context. | suites/workflow/policy-delegation/references/worker-brief.md:3 | rule |
| I290 | In Codex, set `fork_turns: none`. | suites/workflow/policy-delegation/references/worker-brief.md:3 | qualifier |
| I291 | Give enough context to work without the coordinator's chat history. | suites/workflow/policy-delegation/references/worker-brief.md:4 | rule |
| I292 | Before writes, require the worker to confirm its working directory matches the assigned checkout root. | suites/workflow/policy-delegation/references/worker-brief.md:5 | step |
| I293 | If the working directory differs, correct it before commands. | suites/workflow/policy-delegation/references/worker-brief.md:6 | exception |
| I294 | If the working directory differs, correct it before writes. | suites/workflow/policy-delegation/references/worker-brief.md:6 | exception |
| I295 | Use the assigned root for `--root` too. | suites/workflow/policy-delegation/references/worker-brief.md:6 | rule |
| I296 | Use a short paragraph for a small assignment. | suites/workflow/policy-delegation/references/worker-brief.md:7 | qualifier |
| I297 | Retain the same obligations for a small assignment. | suites/workflow/policy-delegation/references/worker-brief.md:7 | qualifier |
| I298 | Include the requested result under **Goal**. | suites/workflow/policy-delegation/references/worker-brief.md:9 | rule |
| I299 | Include the result's relation to the project objective under **Goal**. | suites/workflow/policy-delegation/references/worker-brief.md:9 | rule |
| I300 | Include the assigned slice under **Scope**. | suites/workflow/policy-delegation/references/worker-brief.md:10 | rule |
| I301 | Include the absolute checkout root under **Scope**. | suites/workflow/policy-delegation/references/worker-brief.md:10 | rule |
| I302 | Include write paths under **Scope**. | suites/workflow/policy-delegation/references/worker-brief.md:10 | rule |
| I303 | Include the environment under **Scope**. | suites/workflow/policy-delegation/references/worker-brief.md:10 | rule |
| I304 | Include the integration base under **Scope**. | suites/workflow/policy-delegation/references/worker-brief.md:10 | rule |
| I305 | Distinguish an isolated checkout from the setup project root. | suites/workflow/policy-delegation/references/worker-brief.md:11 | rule |
| I306 | Name forbidden changes. | suites/workflow/policy-delegation/references/worker-brief.md:11 | rule |
| I307 | Include build/output write scopes for checkers, even when source inspection is read-only. | suites/workflow/policy-delegation/references/worker-brief.md:12 | qualifier |
| I308 | Carry applicable standing instructions into every spawn brief. | suites/workflow/policy-delegation/references/worker-brief.md:13 | rule |
| I309 | Carry applicable standing instructions into every resumed brief. | suites/workflow/policy-delegation/references/worker-brief.md:13 | rule |
| I310 | Carry delivery authority into every spawn brief. | suites/workflow/policy-delegation/references/worker-brief.md:13 | rule |
| I311 | Carry delivery authority into every resumed brief. | suites/workflow/policy-delegation/references/worker-brief.md:13 | rule |
| I312 | Include relevant Plan references under **Context**. | suites/workflow/policy-delegation/references/worker-brief.md:14 | rule |
| I313 | Include relevant Task references under **Context**. | suites/workflow/policy-delegation/references/worker-brief.md:14 | rule |
| I314 | Include relevant Spec references under **Context**. | suites/workflow/policy-delegation/references/worker-brief.md:14 | rule |
| I315 | Include current source under **Context**. | suites/workflow/policy-delegation/references/worker-brief.md:14 | rule |
| I316 | Include upstream findings under **Context**. | suites/workflow/policy-delegation/references/worker-brief.md:14 | rule |
| I317 | Include established invocation under **Context**. | suites/workflow/policy-delegation/references/worker-brief.md:15 | rule |
| I318 | Include capabilities under **Context**. | suites/workflow/policy-delegation/references/worker-brief.md:15 | rule |
| I319 | Include selected conditions under **Context**. | suites/workflow/policy-delegation/references/worker-brief.md:15 | rule |
| I320 | Include evidence validity under **Context**. | suites/workflow/policy-delegation/references/worker-brief.md:15 | rule |
| I321 | Link useful supporting project files in `workflow/reference/` or their existing locations. | suites/workflow/policy-delegation/references/worker-brief.md:16 | rule |
| I322 | Take the role from the settings returned by `setup-workflow`. | suites/workflow/policy-delegation/references/worker-brief.md:17 | routing |
| I323 | Take the model from the settings returned by `setup-workflow`. | suites/workflow/policy-delegation/references/worker-brief.md:17 | routing |
| I324 | Take the effort from the settings returned by `setup-workflow`. | suites/workflow/policy-delegation/references/worker-brief.md:17 | routing |
| I325 | Supply scoped assignment from the selected work. | suites/workflow/policy-delegation/references/worker-brief.md:18 | rule |
| I326 | Supply parent from the selected work. | suites/workflow/policy-delegation/references/worker-brief.md:18 | rule |
| I327 | Supply limits from the selected work. | suites/workflow/policy-delegation/references/worker-brief.md:18 | rule |
| I328 | Record runtime IDs separately. | suites/workflow/policy-delegation/references/worker-brief.md:18-19 | rule |
| I329 | Include the assigned phase under **Work**. | suites/workflow/policy-delegation/references/worker-brief.md:20 | rule |
| I330 | Include the return boundary under **Work**. | suites/workflow/policy-delegation/references/worker-brief.md:20 | rule |
| I331 | Include named skill-use instructions for relevant principles under **Guidance**. | suites/workflow/policy-delegation/references/worker-brief.md:21-22 | rule |
| I332 | Include named skill-use instructions for relevant policies under **Guidance**. | suites/workflow/policy-delegation/references/worker-brief.md:21-22 | rule |
| I333 | Include assignment-specific constraints. | suites/workflow/policy-delegation/references/worker-brief.md:22 | rule |
| I334 | Require each assigned skill to be loaded through the harness. | suites/workflow/policy-delegation/references/worker-brief.md:22 | rule |
| I335 | Use the assigned skill by its registered name before starting. | suites/workflow/policy-delegation/references/worker-brief.md:23 | step |
| I336 | Fill prompt-template placeholders with the assigned question. | suites/workflow/policy-delegation/references/worker-brief.md:24 | step |
| I337 | Fill prompt-template placeholders with the source angle. | suites/workflow/policy-delegation/references/worker-brief.md:24 | step |
| I338 | Fill prompt-template placeholders with the actual inputs. | suites/workflow/policy-delegation/references/worker-brief.md:24 | step |
| I339 | Include observable criteria under **Acceptance**. | suites/workflow/policy-delegation/references/worker-brief.md:25 | rule |
| I340 | Include verification commands or recipes under **Acceptance**. | suites/workflow/policy-delegation/references/worker-brief.md:25 | rule |
| I341 | Include required conditions under **Acceptance**. | suites/workflow/policy-delegation/references/worker-brief.md:25 | rule |
| I342 | Operational assignments include the established invocation. | suites/workflow/policy-delegation/references/worker-brief.md:26 | qualifier |
| I343 | Operational assignments include the recipe path. | suites/workflow/policy-delegation/references/worker-brief.md:26 | qualifier |
| I344 | Operational assignments include relevant arguments. | suites/workflow/policy-delegation/references/worker-brief.md:26 | qualifier |
| I345 | Implementation assignments require configured commands. | suites/workflow/policy-delegation/references/worker-brief.md:27 | qualifier |
| I346 | Implementation assignments require final lint/formatting receipts. | suites/workflow/policy-delegation/references/worker-brief.md:27 | qualifier |
| I347 | Use `setup-workflow` for implementation commands. | suites/workflow/policy-delegation/references/worker-brief.md:27 | routing |
| I348 | Include a time or attempt limit under **Budget**. | suites/workflow/policy-delegation/references/worker-brief.md:28 | rule |
| I349 | Include a stopping condition under **Budget**. | suites/workflow/policy-delegation/references/worker-brief.md:28 | rule |
| I350 | Include what to return if blocked under **Budget**. | suites/workflow/policy-delegation/references/worker-brief.md:28 | rule |
| I351 | Include result under **Report**. | suites/workflow/policy-delegation/references/worker-brief.md:29 | rule |
| I352 | Include changed paths and revision under **Report**. | suites/workflow/policy-delegation/references/worker-brief.md:29 | rule |
| I353 | Include actual checks and conditions under **Report**. | suites/workflow/policy-delegation/references/worker-brief.md:29 | rule |
| I354 | Include findings under **Report**. | suites/workflow/policy-delegation/references/worker-brief.md:29 | rule |
| I355 | Include gaps under **Report**. | suites/workflow/policy-delegation/references/worker-brief.md:29 | rule |
| I356 | Bounded specialists invoke their assigned skills. | suites/workflow/policy-delegation/references/worker-brief.md:31 | rule |
| I357 | Bounded specialists apply supplied constraints. | suites/workflow/policy-delegation/references/worker-brief.md:31 | rule |
| I358 | Do not start unassigned later phases. | suites/workflow/policy-delegation/references/worker-brief.md:31-32 | rule |
| I359 | Assign substantive checking explicitly. | suites/workflow/policy-delegation/references/worker-brief.md:33 | rule |
| I360 | Assign integration explicitly. | suites/workflow/policy-delegation/references/worker-brief.md:33 | rule |
| I361 | Assign record writes explicitly. | suites/workflow/policy-delegation/references/worker-brief.md:33 | rule |
| I362 | The coordinator routes substantive checking, integration, and record writes. | suites/workflow/policy-delegation/references/worker-brief.md:33 | definition |
| I363 | Include material human constraints explicitly. | suites/workflow/policy-delegation/references/worker-brief.md:35 | rule |
| I364 | A remote worker needs accessible copies or inline context. | suites/workflow/policy-delegation/references/worker-brief.md:35-36 | qualifier |
| I365 | Local-only paths are insufficient for a remote worker. | suites/workflow/policy-delegation/references/worker-brief.md:36 | qualifier |
| I366 | Relay changed contracts before dependent work resumes. | suites/workflow/policy-delegation/references/worker-brief.md:36 | step |
| I367 | Read-only assignments forbid code edits. | suites/workflow/policy-delegation/references/worker-brief.md:37 | qualifier |
| I368 | Read-only assignments forbid artifact edits. | suites/workflow/policy-delegation/references/worker-brief.md:37 | qualifier |
| I369 | Use exact commit SHAs or captured working snapshots for revision identity. | suites/workflow/policy-delegation/references/worker-brief.md:37-38 | rule |
| I370 | Measurement assignments name both revisions. | suites/workflow/policy-delegation/references/worker-brief.md:38-40 | qualifier |
| I371 | Measurement assignments name the workload. | suites/workflow/policy-delegation/references/worker-brief.md:38-40 | qualifier |
| I372 | Measurement assignments name the sample count. | suites/workflow/policy-delegation/references/worker-brief.md:38-40 | qualifier |
| I373 | Measurement assignments name what one sample measures. | suites/workflow/policy-delegation/references/worker-brief.md:39-40 | qualifier |
| I374 | Measurement assignments name the run order. | suites/workflow/policy-delegation/references/worker-brief.md:39-40 | qualifier |
| I375 | Measurement assignments name the environment. | suites/workflow/policy-delegation/references/worker-brief.md:39-40 | qualifier |
| I376 | Require the measurement conditions in the worker's result. | suites/workflow/policy-delegation/references/worker-brief.md:41 | qualifier |
| I377 | Do not infer the measurement conditions from the number. | suites/workflow/policy-delegation/references/worker-brief.md:41 | rule |
| I378 | Treat the implementation handoff as an illustrative assignment. | suites/workflow/policy-delegation/references/worker-brief.md:43-46 | example |
| I379 | Replace the example's paths with established facts. | suites/workflow/policy-delegation/references/worker-brief.md:45-46 | example |
| I380 | Replace the example's revisions with established facts. | suites/workflow/policy-delegation/references/worker-brief.md:45-46 | example |
| I381 | Replace the example's commands with established facts. | suites/workflow/policy-delegation/references/worker-brief.md:45-46 | example |
| I382 | Replace the example's limits with established facts. | suites/workflow/policy-delegation/references/worker-brief.md:45-46 | example |
| I383 | The example assignment names `agent:implementer`, `gpt-6-luna/xhigh`, and parent workflow coordinator. | suites/workflow/policy-delegation/references/worker-brief.md:48-49 | example |
| I384 | The example goal is to make repeated cancellation safe under the accepted request contract. | suites/workflow/policy-delegation/references/worker-brief.md:50 | example |
| I385 | The example context includes `/repo/workflow/cancel.task`, `/repo/workflow/request.spec`, and supplied impact findings. | suites/workflow/policy-delegation/references/worker-brief.md:51 | example |
| I386 | The example names a supplied commit SHA and dirty-path inventory as its base. | suites/workflow/policy-delegation/references/worker-brief.md:52 | example |
| I387 | The example names `/repo` as its root. | suites/workflow/policy-delegation/references/worker-brief.md:52 | example |
| I388 | The example phase is Feature implementation. | suites/workflow/policy-delegation/references/worker-brief.md:53 | example |
| I389 | The example stops after the patch and self-checks. | suites/workflow/policy-delegation/references/worker-brief.md:53 | example |
| I390 | Acceptance follows separately in the example. | suites/workflow/policy-delegation/references/worker-brief.md:53 | example |
| I391 | The example method uses `execute-task` before editing. | suites/workflow/policy-delegation/references/worker-brief.md:54 | example |
| I392 | The example guidance uses `policy-testing`. | suites/workflow/policy-delegation/references/worker-brief.md:55 | example |
| I393 | The example preserves the terminal-state invariant. | suites/workflow/policy-delegation/references/worker-brief.md:55 | example |
| I394 | The example scope is `/repo/src/request.ts` and `/repo/test/request.test.ts`. | suites/workflow/policy-delegation/references/worker-brief.md:56 | example |
| I395 | The example preserves unrelated changes. | suites/workflow/policy-delegation/references/worker-brief.md:56 | example |
| I396 | The example check is `npm test -- request.test.ts`, established by setup. | suites/workflow/policy-delegation/references/worker-brief.md:57 | example |
| I397 | The example recipe is `/repo/docs/testing.md`. | suites/workflow/policy-delegation/references/worker-brief.md:57 | example |
| I398 | The example acceptance criterion is to cancel twice without repeated side effects. | suites/workflow/policy-delegation/references/worker-brief.md:58 | example |
| I399 | The example acceptance criterion is that completed requests remain unchanged. | suites/workflow/policy-delegation/references/worker-brief.md:58 | example |
| I400 | The example budget is 30 minutes. | suites/workflow/policy-delegation/references/worker-brief.md:59 | example |
| I401 | The example returns blockers or contract gaps to the coordinator. | suites/workflow/policy-delegation/references/worker-brief.md:59 | example |
| I402 | The example returns a patch. | suites/workflow/policy-delegation/references/worker-brief.md:60 | example |
| I403 | The example returns base/snapshot identity. | suites/workflow/policy-delegation/references/worker-brief.md:60 | example |
| I404 | The example returns actual checks. | suites/workflow/policy-delegation/references/worker-brief.md:60 | example |
| I405 | The example returns conditions. | suites/workflow/policy-delegation/references/worker-brief.md:60 | example |
| I406 | The example returns unresolved gaps. | suites/workflow/policy-delegation/references/worker-brief.md:60 | example |
| I407 | The acceptance checker receives its own method. | suites/workflow/policy-delegation/references/worker-brief.md:63 | rule |
| I408 | The acceptance checker receives its own packet. | suites/workflow/policy-delegation/references/worker-brief.md:63 | rule |
| I409 | Stop at a safe boundary. | suites/workflow/policy-delegation/references/pause.md:3 | rule |
| I410 | Leave enough durable state for a cold-start coworker to continue. | suites/workflow/policy-delegation/references/pause.md:3 | rule |
| I411 | Use the pause procedure for an explicit pause. | suites/workflow/policy-delegation/references/pause.md:4 | qualifier |
| I412 | Use the pause procedure for a required handoff. | suites/workflow/policy-delegation/references/pause.md:4 | qualifier |
| I413 | A request to keep going does not trigger a pause. | suites/workflow/policy-delegation/references/pause.md:4 | exception |
| I414 | Stop dispatching new work. | suites/workflow/policy-delegation/references/pause.md:8 | step |
| I415 | Ask each owner to finish its current atomic step. | suites/workflow/policy-delegation/references/pause.md:8-9 | step |
| I416 | Ask each owner to back out only that step's owned changes. | suites/workflow/policy-delegation/references/pause.md:8-9 | exception |
| I417 | Stop owned workers through supported controls. | suites/workflow/policy-delegation/references/pause.md:10 | step |
| I418 | Collect completed outputs. | suites/workflow/policy-delegation/references/pause.md:10 | step |
| I419 | Collect partial state. | suites/workflow/policy-delegation/references/pause.md:10 | step |
| I420 | Record workers that could not stop. | suites/workflow/policy-delegation/references/pause.md:11 | exception |
| I421 | Record external jobs that could not stop. | suites/workflow/policy-delegation/references/pause.md:11 | exception |
| I422 | Do not interrupt unrelated work. | suites/workflow/policy-delegation/references/pause.md:11 | rule |
| I423 | Resource owners save owned edits. | suites/workflow/policy-delegation/references/pause.md:15 | step |
| I424 | Resource owners save evidence. | suites/workflow/policy-delegation/references/pause.md:15 | step |
| I425 | Inspect branch. | suites/workflow/policy-delegation/references/pause.md:15-16 | step |
| I426 | Inspect revision. | suites/workflow/policy-delegation/references/pause.md:16 | step |
| I427 | Inspect worktree. | suites/workflow/policy-delegation/references/pause.md:16 | step |
| I428 | Inspect staged state. | suites/workflow/policy-delegation/references/pause.md:16 | step |
| I429 | Inspect unstaged state. | suites/workflow/policy-delegation/references/pause.md:16 | step |
| I430 | Inspect relevant untracked files. | suites/workflow/policy-delegation/references/pause.md:16 | step |
| I431 | Preserve partial results. | suites/workflow/policy-delegation/references/pause.md:16-17 | rule |
| I432 | Distinguish verified work from unverified work. | suites/workflow/policy-delegation/references/pause.md:16-17 | rule |
| I433 | Do not commit work merely to make the tree look clean. | suites/workflow/policy-delegation/references/pause.md:17-18 | rule |
| I434 | Do not push work merely to make the tree look clean. | suites/workflow/policy-delegation/references/pause.md:17-18 | rule |
| I435 | Do not publish work merely to make the tree look clean. | suites/workflow/policy-delegation/references/pause.md:17-18 | rule |
| I436 | Do not discard work merely to make the tree look clean. | suites/workflow/policy-delegation/references/pause.md:17-18 | rule |
| I437 | The record writer applies `policy-records` to material outstanding work. | suites/workflow/policy-delegation/references/pause.md:22-24 | routing |
| I438 | Update the owning Task through its procedure. | suites/workflow/policy-delegation/references/pause.md:24 | qualifier |
| I439 | Use an existing supporting note when no Task exists. | suites/workflow/policy-delegation/references/pause.md:24-25 | exception |
| I440 | Keep substantial supporting notes in `workflow/reference/` or the project's existing location. | suites/workflow/policy-delegation/references/pause.md:25-26 | rule |
| I441 | The record writer records intent. | suites/workflow/policy-delegation/references/pause.md:27-28 | rule |
| I442 | The record writer records decisions. | suites/workflow/policy-delegation/references/pause.md:27-28 | rule |
| I443 | The record writer records exact state. | suites/workflow/policy-delegation/references/pause.md:27-28 | rule |
| I444 | The record writer records completed checks and conditions. | suites/workflow/policy-delegation/references/pause.md:27-28 | rule |
| I445 | The record writer records unresolved issues. | suites/workflow/policy-delegation/references/pause.md:28 | rule |
| I446 | The record writer records resource ownership. | suites/workflow/policy-delegation/references/pause.md:28 | rule |
| I447 | The record writer records evidence paths. | suites/workflow/policy-delegation/references/pause.md:28 | rule |
| I448 | The record writer records the first resume action. | suites/workflow/policy-delegation/references/pause.md:28 | rule |
| I449 | Link prior records instead of copying them. | suites/workflow/policy-delegation/references/pause.md:29 | rule |
| I450 | Keep the checkpoint durable. | suites/workflow/policy-delegation/references/pause.md:29-30 | rule |
| I451 | Keep the checkpoint accessible to the next coworker. | suites/workflow/policy-delegation/references/pause.md:29-30 | rule |
| I452 | State any persistence limitation. | suites/workflow/policy-delegation/references/pause.md:30 | rule |
| I453 | Return the checkpoint path. | suites/workflow/policy-delegation/references/pause.md:34-35 | step |
| I454 | Return saved versus unsaved state. | suites/workflow/policy-delegation/references/pause.md:34-35 | step |
| I455 | Return remaining worker status. | suites/workflow/policy-delegation/references/pause.md:34-35 | step |
| I456 | Return the first resume action. | suites/workflow/policy-delegation/references/pause.md:34-35 | step |
| I457 | On resumption, assign `catch-up` to recover state. | suites/workflow/policy-delegation/references/pause.md:36 | qualifier |
| I458 | On resumption, assign checking of consequential claims before accepting delayed outputs. | suites/workflow/policy-delegation/references/pause.md:36-38 | qualifier |
| I459 | A checkpoint records a stop. | suites/workflow/policy-delegation/references/pause.md:40 | definition |
| I460 | A checkpoint does not record completion. | suites/workflow/policy-delegation/references/pause.md:40 | qualifier |
| I461 | A checkpoint does not record acceptance. | suites/workflow/policy-delegation/references/pause.md:40 | qualifier |
| I462 | Stale evidence remains stale after a pause. | suites/workflow/policy-delegation/references/pause.md:41 | qualifier |