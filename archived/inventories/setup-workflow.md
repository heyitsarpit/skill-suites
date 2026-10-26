# Inventory: setup-workflow

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | The skill name is `setup-workflow`. | suites/workflow/setup-workflow/SKILL.md:2 | definition |
| I2 | The skill configures this repository's installed workflow suite. | suites/workflow/setup-workflow/SKILL.md:4 | definition |
| I3 | Establish project intent. | suites/workflow/setup-workflow/SKILL.md:4 | step |
| I4 | Confirm model preferences. | suites/workflow/setup-workflow/SKILL.md:4 | step |
| I5 | Record available CLI, lint, and formatter commands. | suites/workflow/setup-workflow/SKILL.md:5 | step |
| I6 | Use the skill for initial setup or configuration changes. | suites/workflow/setup-workflow/SKILL.md:5-6 | routing |
| I7 | The skill's metadata kind is `procedure`. | suites/workflow/setup-workflow/SKILL.md:7-8 | definition |
| I8 | Configure the installed suite for the project. | suites/workflow/setup-workflow/SKILL.md:13 | rule |
| I9 | Reuse defaults. | suites/workflow/setup-workflow/SKILL.md:13 | rule |
| I10 | Keep setup a short conversation. | suites/workflow/setup-workflow/SKILL.md:13 | qualifier |
| I11 | For a graph-only assignment, read `references/agent-graph.md`. | suites/workflow/setup-workflow/SKILL.md:14 | routing |
| I12 | For a graph-only assignment, return the graph. | suites/workflow/setup-workflow/SKILL.md:14 | step |
| I13 | Do not run configuration setup for a graph-only assignment. | suites/workflow/setup-workflow/SKILL.md:15 | exception |
| I14 | Start by reusing the request and conversation. | suites/workflow/setup-workflow/SKILL.md:19 | step |
| I15 | If the project's purpose is unclear, ask: “What are you building here, and do you have a preferred stack?” | suites/workflow/setup-workflow/SKILL.md:19-20 | example |
| I16 | Wait for the answer before searching for tools. | suites/workflow/setup-workflow/SKILL.md:21 | qualifier |
| I17 | Wait for the answer before writing files. | suites/workflow/setup-workflow/SKILL.md:21 | qualifier |
| I18 | The user describes the outcome. | suites/workflow/setup-workflow/SKILL.md:22 | definition |
| I19 | Infer technical scope. | suites/workflow/setup-workflow/SKILL.md:22 | rule |
| I20 | Identify the project root. | suites/workflow/setup-workflow/SKILL.md:26 | step |
| I21 | Identify the harness. | suites/workflow/setup-workflow/SKILL.md:26 | step |
| I22 | Identify the installed suite. | suites/workflow/setup-workflow/SKILL.md:26 | step |
| I23 | Read project instructions. | suites/workflow/setup-workflow/SKILL.md:26 | step |
| I24 | Read package scripts. | suites/workflow/setup-workflow/SKILL.md:26 | step |
| I25 | Read existing model settings. | suites/workflow/setup-workflow/SKILL.md:26 | step |
| I26 | Read existing lint settings. | suites/workflow/setup-workflow/SKILL.md:26 | step |
| I27 | Stay within the repository unless the user supplies an external path. | suites/workflow/setup-workflow/SKILL.md:27 | exception |
| I28 | Record the absolute root. | suites/workflow/setup-workflow/SKILL.md:28 | step |
| I29 | Confirm the working directory before any writes. | suites/workflow/setup-workflow/SKILL.md:28 | qualifier |
| I30 | Do not audit every installed skill. | suites/workflow/setup-workflow/SKILL.md:29 | rule |
| I31 | Do not search neighboring projects for missing tools. | suites/workflow/setup-workflow/SKILL.md:29 | rule |
| I32 | Use `setup-workflow` for existing choices and routing defaults. | suites/workflow/setup-workflow/SKILL.md:33 | routing |
| I33 | Keep existing choices. | suites/workflow/setup-workflow/SKILL.md:34 | rule |
| I34 | Offer different models or reasoning effort when the user wants a change. | suites/workflow/setup-workflow/SKILL.md:34 | qualifier |
| I35 | Show only changed choices. | suites/workflow/setup-workflow/SKILL.md:34-35 | qualifier |
| I36 | Validate unique model choices against the session's advertised options. | suites/workflow/setup-workflow/SKILL.md:36 | step |
| I37 | Validate unique effort choices against the session's advertised options. | suites/workflow/setup-workflow/SKILL.md:36 | step |
| I38 | Ask about unavailable choices. | suites/workflow/setup-workflow/SKILL.md:37 | exception |
| I39 | Do not search the filesystem for unavailable choices. | suites/workflow/setup-workflow/SKILL.md:37 | exception |
| I40 | Apply confirmed changes to the installed routing table. | suites/workflow/setup-workflow/SKILL.md:37 | step |
| I41 | Keep the current root's model. | suites/workflow/setup-workflow/SKILL.md:38 | rule |
| I42 | Preserve names. | suites/workflow/setup-workflow/SKILL.md:38 | rule |
| I43 | Preserve invocation policies. | suites/workflow/setup-workflow/SKILL.md:38 | rule |
| I44 | Preserve unrelated settings. | suites/workflow/setup-workflow/SKILL.md:38 | rule |
| I45 | Recommend lint commands from project scripts or the chosen stack. | suites/workflow/setup-workflow/SKILL.md:42 | step |
| I46 | Recommend formatter commands from project scripts or the chosen stack. | suites/workflow/setup-workflow/SKILL.md:42 | step |
| I47 | Let the user confirm the recommended commands. | suites/workflow/setup-workflow/SKILL.md:42-43 | step |
| I48 | Infer file scope. | suites/workflow/setup-workflow/SKILL.md:44 | step |
| I49 | Record commands in the installed `setup-workflow` skill's `references/tools.md`. | suites/workflow/setup-workflow/SKILL.md:44-45 | step |
| I50 | Record working directories in the installed `setup-workflow` skill's `references/tools.md`. | suites/workflow/setup-workflow/SKILL.md:44-45 | step |
| I51 | Record file scopes in the installed `setup-workflow` skill's `references/tools.md`. | suites/workflow/setup-workflow/SKILL.md:44-45 | step |
| I52 | Record write/check behavior in the installed `setup-workflow` skill's `references/tools.md`. | suites/workflow/setup-workflow/SKILL.md:44-45 | step |
| I53 | Leave missing tools unconfigured. | suites/workflow/setup-workflow/SKILL.md:45-46 | exception |
| I54 | Record confirmed model preferences in `references/agents.md`. | suites/workflow/setup-workflow/SKILL.md:47 | step |
| I55 | Setup owns these configuration writes. | suites/workflow/setup-workflow/SKILL.md:48 | rule |
| I56 | Consumers invoke `setup-workflow` for lookup. | suites/workflow/setup-workflow/SKILL.md:48 | routing |
| I57 | Install only requested tooling. | suites/workflow/setup-workflow/SKILL.md:49 | qualifier |
| I58 | Setup does not start application implementation. | suites/workflow/setup-workflow/SKILL.md:49 | rule |
| I59 | Find the workflow CLI through PATH or project instructions. | suites/workflow/setup-workflow/SKILL.md:51 | step |
| I60 | If the workflow CLI is found, run `--help`. | suites/workflow/setup-workflow/SKILL.md:51 | qualifier |
| I61 | If the workflow CLI is found, record its invocation in the installed `setup-workflow` skill's `references/tools.md`. | suites/workflow/setup-workflow/SKILL.md:51-52 | qualifier |
| I62 | Query records only when project-owned workflow records exist. | suites/workflow/setup-workflow/SKILL.md:53 | qualifier |
| I63 | Run global validation on those records. | suites/workflow/setup-workflow/SKILL.md:54 | step |
| I64 | Rebuild a stale index with the established CLI. | suites/workflow/setup-workflow/SKILL.md:55 | qualifier |
| I65 | Recheck after rebuilding a stale index. | suites/workflow/setup-workflow/SKILL.md:55 | qualifier |
| I66 | Return other unresolved diagnostics. | suites/workflow/setup-workflow/SKILL.md:55 | step |
| I67 | Report missing tools. | suites/workflow/setup-workflow/SKILL.md:56 | step |
| I68 | Do not expand setup into an unrelated repository investigation. | suites/workflow/setup-workflow/SKILL.md:56 | rule |
| I69 | Return changed settings. | suites/workflow/setup-workflow/SKILL.md:60 | step |
| I70 | Return configuration locations. | suites/workflow/setup-workflow/SKILL.md:60 | step |
| I71 | Return available commands. | suites/workflow/setup-workflow/SKILL.md:60 | step |
| I72 | Return missing prerequisites. | suites/workflow/setup-workflow/SKILL.md:60 | step |
| I73 | Name one next action. | suites/workflow/setup-workflow/SKILL.md:61 | threshold |
| I74 | Stop after naming one next action. | suites/workflow/setup-workflow/SKILL.md:61 | step |
| I75 | Setup does not select a task. | suites/workflow/setup-workflow/SKILL.md:61 | rule |
| I76 | Setup does not launch workers. | suites/workflow/setup-workflow/SKILL.md:61 | rule |
| I77 | Setup does not generate a graph. | suites/workflow/setup-workflow/SKILL.md:61 | rule |
| I78 | Use `references/agent-graph.md` only for an explicit graph request or a complex program. | suites/workflow/setup-workflow/SKILL.md:62-63 | qualifier |
| I79 | The following section is merged from the archived `workflow-configuration` package. | suites/workflow/setup-workflow/SKILL.md:65-67 | definition |
| I80 | A later rewrite integrates the archived content. | suites/workflow/setup-workflow/SKILL.md:67 | definition |
| I81 | Return the recorded settings needed for the current assignment. | suites/workflow/setup-workflow/SKILL.md:71 | step |
| I82 | Keep this lookup read-only. | suites/workflow/setup-workflow/SKILL.md:71 | rule |
| I83 | Read `references/tools.md` for CLI commands. | suites/workflow/setup-workflow/SKILL.md:72 | routing |
| I84 | Read `references/tools.md` for lint commands. | suites/workflow/setup-workflow/SKILL.md:72 | routing |
| I85 | Read `references/tools.md` for formatter commands. | suites/workflow/setup-workflow/SKILL.md:72 | routing |
| I86 | Read `references/agents.md` for role assignments. | suites/workflow/setup-workflow/SKILL.md:73 | routing |
| I87 | Read `references/agents.md` for model assignments. | suites/workflow/setup-workflow/SKILL.md:73 | routing |
| I88 | Read `references/agents.md` for effort assignments. | suites/workflow/setup-workflow/SKILL.md:73 | routing |
| I89 | Distinguish recorded settings from unconfigured prerequisites. | suites/workflow/setup-workflow/SKILL.md:74 | rule |
| I90 | Return only relevant entries. | suites/workflow/setup-workflow/SKILL.md:74 | qualifier |
| I91 | Report missing settings. | suites/workflow/setup-workflow/SKILL.md:75 | step |
| I92 | Recommend `setup-workflow` when settings are missing. | suites/workflow/setup-workflow/SKILL.md:75 | routing |
| I93 | Do not start setup when recommending `setup-workflow`. | suites/workflow/setup-workflow/SKILL.md:75 | exception |
| I94 | Do not install tooling when recommending `setup-workflow`. | suites/workflow/setup-workflow/SKILL.md:75 | exception |
| I95 | Project setup owns changes to these installed records. | suites/workflow/setup-workflow/SKILL.md:76 | rule |
| I96 | The defaults apply to delegated phase owners. | suites/workflow/setup-workflow/references/agents.md:4 | qualifier |
| I97 | The current root retains its session model. | suites/workflow/setup-workflow/references/agents.md:4 | rule |
| I98 | The current root retains its session effort. | suites/workflow/setup-workflow/references/agents.md:4 | rule |
| I99 | Record exposed values or mark them inherited. | suites/workflow/setup-workflow/references/agents.md:5 | rule |
| I100 | Names identify phase ownership. | suites/workflow/setup-workflow/references/agents.md:5 | definition |
| I101 | Names do not identify custom prompts. | suites/workflow/setup-workflow/references/agents.md:5 | definition |
| I102 | Select only needed owners. | suites/workflow/setup-workflow/references/agents.md:6 | qualifier |
| I103 | A model default does not authorize launching the whole table. | suites/workflow/setup-workflow/references/agents.md:6 | rule |
| I104 | `agent:workflow-coordinator` owns “Dispatch and gates”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:10 | routing |
| I105 | `agent:setup-owner` owns “Capabilities and config”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:11 | routing |
| I106 | `agent:planning-interviewer` owns “Intent and question rounds”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:12 | routing |
| I107 | `agent:plan-writer` owns “Plan decisions”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:13 | routing |
| I108 | `agent:task-designer` owns “Tasks and dependencies”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:14 | routing |
| I109 | `agent:workflow-designer` owns “Phases and handoffs”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:15 | routing |
| I110 | `agent:record-writer` owns “Evidence and status”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:16 | routing |
| I111 | `agent:spec-author` owns “Spec intake and edits”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:17 | routing |
| I112 | `agent:impact-investigator` owns “Boundaries and risks”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:18 | routing |
| I113 | `agent:correctness-designer` owns “Models and invariants”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:19 | routing |
| I114 | `agent:composition-designer` owns “Protocols and dependencies”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:20 | routing |
| I115 | `agent:verification-designer` owns “Checks and diagnostics”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:21 | routing |
| I116 | `agent:spec-checker` owns “Contract verdict”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:22 | routing |
| I117 | `agent:performance-designer` owns “Workload and cost model”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:23 | routing |
| I118 | `agent:performance-analyst` owns “Costs and reductions”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:24 | routing |
| I119 | `agent:source-investigator` owns “Source/history evidence”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:25 | routing |
| I120 | `agent:diagnostician` owns “Reproduction and causes”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:26 | routing |
| I121 | `agent:evidence-synthesizer` owns “Reconciled conclusions”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:27 | routing |
| I122 | `agent:explainer` owns “Mechanism and rationale”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:28 | routing |
| I123 | `agent:implementer` owns “Code and self-checks”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:29 | routing |
| I124 | `agent:integrator` owns “Assembly and conflicts”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:30 | routing |
| I125 | `agent:runtime-operator` owns “Runtime evidence”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:31 | routing |
| I126 | `agent:measurement-checker` owns “Measurement verdict”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:32 | routing |
| I127 | `agent:acceptance-checker` owns “Acceptance verdict”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:33 | routing |
| I128 | `agent:code-reviewer` owns “Code/standards findings”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:34 | routing |
| I129 | `agent:review-lead` owns “Review verdict”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:35 | routing |
| I130 | `agent:delivery-operator` owns “PR lifecycle and landing”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:36 | routing |
| I131 | `agent:resource-operator` owns “Resources and cleanup”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:37 | routing |
| I132 | `agent:experiment-author` owns “Experiments and harnesses”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:38 | routing |
| I133 | `agent:candidate` owns “Independent alternative”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:39 | routing |
| I134 | `agent:arena-judge` owns “Candidate scores”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:40 | routing |
| I135 | `agent:evaluation-designer` owns “Trials and private rubric”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:41 | routing |
| I136 | `agent:evaluation-judge` owns “Blinded trial scores”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:42 | routing |
| I137 | `agent:reflection-judgment-reviewer` owns “Reasoning findings”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:43 | routing |
| I138 | `agent:reflection-tooling-reviewer` owns “Tool-use findings”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:44 | routing |
| I139 | `agent:reflection-divergent-reviewer` owns “Missed alternatives”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:45 | routing |
| I140 | `agent:learning-analyst` owns “Models and guidance”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:46 | routing |
| I141 | `agent:skill-author` owns “Skill package”; its model is `gpt-6-luna` and its reasoning effort is `xhigh`. | suites/workflow/setup-workflow/references/agents.md:47 | routing |