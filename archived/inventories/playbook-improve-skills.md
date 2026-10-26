# Inventory: playbook-improve-skills

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Own this slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/authoring-a-skill.md:3 | routing |
| I2 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/authoring-a-skill.md:3 | routing |
| I3 | Use the `coordination-policy` skill for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/authoring-a-skill.md:4-5 | routing |
| I4 | For learning without a clear model, assign `agent:learning-analyst` to derive-guidance first. | archived/workflow/playbooks-v1/authoring-a-skill.md:7-8 | routing |
| I5 | Use the `derive-guidance` skill for derive-guidance. | archived/workflow/playbooks-v1/authoring-a-skill.md:7-8 | routing |
| I6 | For requested retrospectives, the coordinator runs reflect. | archived/workflow/playbooks-v1/authoring-a-skill.md:8-10 | routing |
| I7 | For requested retrospectives, reflect has conditional phase owners. | archived/workflow/playbooks-v1/authoring-a-skill.md:8-10 | routing |
| I8 | Use the `reflect` skill for reflect. | archived/workflow/playbooks-v1/authoring-a-skill.md:8-10 | routing |
| I9 | The skill author reads the requested purpose. | archived/workflow/playbooks-v1/authoring-a-skill.md:12-14 | step |
| I10 | The skill author reads the existing package. | archived/workflow/playbooks-v1/authoring-a-skill.md:12-14 | step |
| I11 | The skill author reads suite conventions. | archived/workflow/playbooks-v1/authoring-a-skill.md:12-14 | step |
| I12 | The skill author reads relevant owners. | archived/workflow/playbooks-v1/authoring-a-skill.md:12-14 | step |
| I13 | State the trigger. | archived/workflow/playbooks-v1/authoring-a-skill.md:13-14 | rule |
| I14 | State the intended reader. | archived/workflow/playbooks-v1/authoring-a-skill.md:13-14 | rule |
| I15 | State established inputs. | archived/workflow/playbooks-v1/authoring-a-skill.md:13-14 | rule |
| I16 | State permitted writes. | archived/workflow/playbooks-v1/authoring-a-skill.md:13-14 | rule |
| I17 | State the output. | archived/workflow/playbooks-v1/authoring-a-skill.md:13-14 | rule |
| I18 | State completion proof. | archived/workflow/playbooks-v1/authoring-a-skill.md:13-14 | rule |
| I19 | Use the `coordination-policy` skill for multi-role handoffs. | archived/workflow/playbooks-v1/authoring-a-skill.md:14 | routing |
| I20 | Obvious conversational readers need no owner table. | archived/workflow/playbooks-v1/authoring-a-skill.md:15 | exception |
| I21 | Obvious conversational readers need no additional hierarchy. | archived/workflow/playbooks-v1/authoring-a-skill.md:15 | exception |
| I22 | Extend an existing owner when it already covers the method. | archived/workflow/playbooks-v1/authoring-a-skill.md:16 | rule |
| I23 | Use the `writing` skill. | archived/workflow/playbooks-v1/authoring-a-skill.md:17-18 | routing |
| I24 | Lead with prescriptions. | archived/workflow/playbooks-v1/authoring-a-skill.md:17-18 | rule |
| I25 | Name actual paths. | archived/workflow/playbooks-v1/authoring-a-skill.md:18-19 | rule |
| I26 | Name supported commands. | archived/workflow/playbooks-v1/authoring-a-skill.md:18-19 | rule |
| I27 | Invoke each required skill by registered name at its trigger. | archived/workflow/playbooks-v1/authoring-a-skill.md:18-19 | rule |
| I28 | For each required skill, state what to apply or return. | archived/workflow/playbooks-v1/authoring-a-skill.md:18-19 | rule |
| I29 | Link the skill's own references where needed. | archived/workflow/playbooks-v1/authoring-a-skill.md:19 | rule |
| I30 | Inline short instructions. | archived/workflow/playbooks-v1/authoring-a-skill.md:20 | rule |
| I31 | Keep substantial conditional detail in references. | archived/workflow/playbooks-v1/authoring-a-skill.md:20 | rule |
| I32 | Keep substantial role-specific detail in references. | archived/workflow/playbooks-v1/authoring-a-skill.md:20 | rule |
| I33 | Keep agent names in playbooks. | archived/workflow/playbooks-v1/authoring-a-skill.md:20-21 | rule |
| I34 | Keep staffing in playbooks. | archived/workflow/playbooks-v1/authoring-a-skill.md:20-21 | rule |
| I35 | Skills define reusable methods. | archived/workflow/playbooks-v1/authoring-a-skill.md:21 | definition |
| I36 | Move bootstrap to its upstream owner before shortening leaves. | archived/workflow/playbooks-v1/authoring-a-skill.md:21-22 | rule |
| I37 | Move unresolved authority to its upstream owner before shortening leaves. | archived/workflow/playbooks-v1/authoring-a-skill.md:21-22 | rule |
| I38 | Preserve local operational invariants. | archived/workflow/playbooks-v1/authoring-a-skill.md:22 | rule |
| I39 | Preserve direct-entry prerequisites. | archived/workflow/playbooks-v1/authoring-a-skill.md:22 | rule |
| I40 | Align with the `keep-intent-aligned` skill. | archived/workflow/playbooks-v1/authoring-a-skill.md:23-25 | routing |
| I41 | Align with the `encode-lessons-in-structure` skill. | archived/workflow/playbooks-v1/authoring-a-skill.md:23-25 | routing |
| I42 | Resolve competing rules with their owner. | archived/workflow/playbooks-v1/authoring-a-skill.md:24-25 | rule |
| I43 | Keep proposal, accepted guidance, and structural enforcement distinct. | archived/workflow/playbooks-v1/authoring-a-skill.md:25 | rule |
| I44 | Write the agreed package at its supplied location. | archived/workflow/playbooks-v1/authoring-a-skill.md:26-28 | rule |
| I45 | Write the agreed package at its established location. | archived/workflow/playbooks-v1/authoring-a-skill.md:26-28 | rule |
| I46 | Preserve unrelated metadata. | archived/workflow/playbooks-v1/authoring-a-skill.md:27-28 | rule |
| I47 | Follow the suite's kind conventions. | archived/workflow/playbooks-v1/authoring-a-skill.md:27-28 | rule |
| I48 | Follow the suite's invocation conventions. | archived/workflow/playbooks-v1/authoring-a-skill.md:27-28 | rule |
| I49 | Do not invent a platform configuration format. | archived/workflow/playbooks-v1/authoring-a-skill.md:27-28 | rule |
| I50 | The acceptance checker checks frontmatter. | archived/workflow/playbooks-v1/authoring-a-skill.md:29-32 | step |
| I51 | The acceptance checker checks the name. | archived/workflow/playbooks-v1/authoring-a-skill.md:29-32 | step |
| I52 | The acceptance checker checks links. | archived/workflow/playbooks-v1/authoring-a-skill.md:29-32 | step |
| I53 | The acceptance checker checks policy. | archived/workflow/playbooks-v1/authoring-a-skill.md:29-32 | step |
| I54 | The acceptance checker checks the full diff. | archived/workflow/playbooks-v1/authoring-a-skill.md:29-32 | step |
| I55 | Run the available validator. | archived/workflow/playbooks-v1/authoring-a-skill.md:29-30 | step |
| I56 | Run every new executable helper. | archived/workflow/playbooks-v1/authoring-a-skill.md:29-30 | step |
| I57 | Return needed behavioral trials to the coordinator for Eval. | archived/workflow/playbooks-v1/authoring-a-skill.md:30-31 | routing |
| I58 | Return defects to the skill author. | archived/workflow/playbooks-v1/authoring-a-skill.md:31-32 | routing |
| I59 | Check corrected packages within budget. | archived/workflow/playbooks-v1/authoring-a-skill.md:31-32 | step |
| I60 | Preserve required behavior checks as open until exercised. | archived/workflow/playbooks-v1/authoring-a-skill.md:32 | rule |
| I61 | Return files. | archived/workflow/playbooks-v1/authoring-a-skill.md:33-35 | step |
| I62 | Return the snapshot. | archived/workflow/playbooks-v1/authoring-a-skill.md:33-35 | step |
| I63 | Return verdicts. | archived/workflow/playbooks-v1/authoring-a-skill.md:33-35 | step |
| I64 | Return evidence. | archived/workflow/playbooks-v1/authoring-a-skill.md:33-35 | step |
| I65 | Give the delivery operator applicable Opening a PR steps only when publication is granted. | archived/workflow/playbooks-v1/authoring-a-skill.md:34-35 | exception |
| I66 | Structural validity alone proves no behavior. | archived/workflow/playbooks-v1/authoring-a-skill.md:35 | qualifier |
| I67 | Reply with the package. | archived/workflow/playbooks-v1/authoring-a-skill.md:37 | rule |
| I68 | Reply with decision-changing prescriptions. | archived/workflow/playbooks-v1/authoring-a-skill.md:37 | rule |
| I69 | Reply with reused owners. | archived/workflow/playbooks-v1/authoring-a-skill.md:37 | rule |
| I70 | Reply with validation. | archived/workflow/playbooks-v1/authoring-a-skill.md:37 | rule |
| I71 | Reply with behavior limits. | archived/workflow/playbooks-v1/authoring-a-skill.md:37 | rule |
| I72 | Own this slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/eval.md:3 | routing |
| I73 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/eval.md:3 | routing |
| I74 | Use the `coordination-policy` skill for actual worker dispatch, bounded methods, independent gates, repair routing, and stop/checkpoint handback. | archived/workflow/playbooks-v1/eval.md:4-5 | routing |
| I75 | Design blinded trials. | archived/workflow/playbooks-v1/eval.md:7-8 | step |
| I76 | Run ordinary tasks. | archived/workflow/playbooks-v1/eval.md:7-8 | step |
| I77 | Judge outputs. | archived/workflow/playbooks-v1/eval.md:7-8 | step |
| I78 | Return an evidence-backed recommendation. | archived/workflow/playbooks-v1/eval.md:7-8 | step |
| I79 | State the variants. | archived/workflow/playbooks-v1/eval.md:10-12 | step |
| I80 | State the target behavior. | archived/workflow/playbooks-v1/eval.md:10-12 | step |
| I81 | State realistic tasks. | archived/workflow/playbooks-v1/eval.md:10-12 | step |
| I82 | State the trial count. | archived/workflow/playbooks-v1/eval.md:10-12 | step |
| I83 | State the models. | archived/workflow/playbooks-v1/eval.md:10-12 | step |
| I84 | State the budget. | archived/workflow/playbooks-v1/eval.md:10-12 | step |
| I85 | Use experiment design. | archived/workflow/playbooks-v1/eval.md:10-12 | routing |
| I86 | Return 3–6 gradeable criteria. | archived/workflow/playbooks-v1/eval.md:11-12 | threshold |
| I87 | Return a private rubric. | archived/workflow/playbooks-v1/eval.md:11-12 | step |
| I88 | Return ordinary prompts. | archived/workflow/playbooks-v1/eval.md:11-12 | step |
| I89 | Return executable checks. | archived/workflow/playbooks-v1/eval.md:11-12 | step |
| I90 | Give each trial its raw task. | archived/workflow/playbooks-v1/eval.md:13-17 | step |
| I91 | Give each trial its permitted workspace. | archived/workflow/playbooks-v1/eval.md:13-17 | step |
| I92 | Hold the rubric out of each trial's context. | archived/workflow/playbooks-v1/eval.md:13-15 | rule |
| I93 | Hold the answer key out of each trial's context. | archived/workflow/playbooks-v1/eval.md:13-15 | rule |
| I94 | Hold the suspected defect out of each trial's context. | archived/workflow/playbooks-v1/eval.md:13-15 | rule |
| I95 | Hold other candidates out of each trial's context. | archived/workflow/playbooks-v1/eval.md:13-15 | rule |
| I96 | Hold model/variant labels out of each trial's context. | archived/workflow/playbooks-v1/eval.md:13-15 | rule |
| I97 | Check actual tool access. | archived/workflow/playbooks-v1/eval.md:15-16 | step |
| I98 | Separate directories alone are not security isolation. | archived/workflow/playbooks-v1/eval.md:15-16 | qualifier |
| I99 | Disclose any blinding limit. | archived/workflow/playbooks-v1/eval.md:15-16 | rule |
| I100 | Give the setup owner only isolation. | archived/workflow/playbooks-v1/eval.md:17 | rule |
| I101 | Use the `eval` skill for isolation. | archived/workflow/playbooks-v1/eval.md:17 | routing |
| I102 | Dispatch trials with the owners appropriate to their ordinary tasks. | archived/workflow/playbooks-v1/eval.md:18-20 | step |
| I103 | Have each worker retain artifacts. | archived/workflow/playbooks-v1/eval.md:19-20 | step |
| I104 | Have each worker retain checks. | archived/workflow/playbooks-v1/eval.md:19-20 | step |
| I105 | Have each worker retain scoped activity. | archived/workflow/playbooks-v1/eval.md:19-20 | step |
| I106 | Keep failed runs. | archived/workflow/playbooks-v1/eval.md:19-20 | rule |
| I107 | Keep blocked runs. | archived/workflow/playbooks-v1/eval.md:19-20 | rule |
| I108 | Keep missing runs. | archived/workflow/playbooks-v1/eval.md:19-20 | rule |
| I109 | Do not grade skill use from self-report. | archived/workflow/playbooks-v1/eval.md:20 | rule |
| I110 | Apply judging to neutral-labelled outputs. | archived/workflow/playbooks-v1/eval.md:21-23 | step |
| I111 | Use configured model diversity when available. | archived/workflow/playbooks-v1/eval.md:22-23 | qualifier |
| I112 | Disclose same-family limits. | archived/workflow/playbooks-v1/eval.md:22-23 | rule |
| I113 | Disclose hidden identity leaks. | archived/workflow/playbooks-v1/eval.md:22-23 | rule |
| I114 | Apply outcome checking. | archived/workflow/playbooks-v1/eval.md:24-27 | step |
| I115 | Read every output end to end. | archived/workflow/playbooks-v1/eval.md:24-26 | step |
| I116 | Rerun checks. | archived/workflow/playbooks-v1/eval.md:24-26 | step |
| I117 | Inspect decisive actions. | archived/workflow/playbooks-v1/eval.md:24-26 | step |
| I118 | Resolve disagreement against artifacts. | archived/workflow/playbooks-v1/eval.md:25-26 | rule |
| I119 | Separate product quality from following the intended method. | archived/workflow/playbooks-v1/eval.md:26-27 | rule |
| I120 | Return missing evidence to the coordinator. | archived/workflow/playbooks-v1/eval.md:28-29 | routing |
| I121 | Return invalid conditions to the coordinator. | archived/workflow/playbooks-v1/eval.md:28-29 | routing |
| I122 | The coordinator assigns setup repairs. | archived/workflow/playbooks-v1/eval.md:28-29 | routing |
| I123 | The coordinator assigns affected trial reruns within budget. | archived/workflow/playbooks-v1/eval.md:28-29 | routing |
| I124 | Preserve the rubric. | archived/workflow/playbooks-v1/eval.md:29 | rule |
| I125 | Preserve prior results. | archived/workflow/playbooks-v1/eval.md:29 | rule |
| I126 | Apply synthesis. | archived/workflow/playbooks-v1/eval.md:30-33 | step |
| I127 | Recommend adopt, revise, retain, or inconclusive. | archived/workflow/playbooks-v1/eval.md:30-32 | rule |
| I128 | A single successful task proves only that case. | archived/workflow/playbooks-v1/eval.md:31-33 | qualifier |
| I129 | Return the recommendation to the coordinator for authorized Authoring a skill work and affected reruns. | archived/workflow/playbooks-v1/eval.md:32-33 | routing |
| I130 | `agent:record-writer` stores material findings in owning records. | archived/workflow/playbooks-v1/eval.md:34-35 | routing |
| I131 | `agent:resource-operator` cleans up only after evidence is retained. | archived/workflow/playbooks-v1/eval.md:34-35 | exception |
| I132 | Reply with variants. | archived/workflow/playbooks-v1/eval.md:37-38 | rule |
| I133 | Reply with the rubric. | archived/workflow/playbooks-v1/eval.md:37-38 | rule |
| I134 | Reply with counts/conditions. | archived/workflow/playbooks-v1/eval.md:37-38 | rule |
| I135 | Reply with verdicts. | archived/workflow/playbooks-v1/eval.md:37-38 | rule |
| I136 | Reply with failures. | archived/workflow/playbooks-v1/eval.md:37-38 | rule |
| I137 | Reply with evidence. | archived/workflow/playbooks-v1/eval.md:37-38 | rule |
| I138 | Reply with the recommendation. | archived/workflow/playbooks-v1/eval.md:37-38 | rule |
| I139 | Reply with limits. | archived/workflow/playbooks-v1/eval.md:37-38 | rule |