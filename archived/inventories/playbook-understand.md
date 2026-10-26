# Inventory: playbook-understand

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Own this slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/investigation.md:3 | routing |
| I2 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/investigation.md:3 | rule |
| I3 | Use the `coordination-policy` skill for actual worker dispatch. | archived/workflow/playbooks-v1/investigation.md:4-5 | routing |
| I4 | Use the `coordination-policy` skill for bounded methods. | archived/workflow/playbooks-v1/investigation.md:4-5 | routing |
| I5 | Use the `coordination-policy` skill for independent gates. | archived/workflow/playbooks-v1/investigation.md:4-5 | routing |
| I6 | Use the `coordination-policy` skill for repair routing. | archived/workflow/playbooks-v1/investigation.md:4-5 | routing |
| I7 | Use the `coordination-policy` skill for stop/checkpoint handback. | archived/workflow/playbooks-v1/investigation.md:4-5 | routing |
| I8 | Use for behavior, rationale, impact, or a decision recommendation. | archived/workflow/playbooks-v1/investigation.md:7 | qualifier |
| I9 | The endpoint is a cited answer. | archived/workflow/playbooks-v1/investigation.md:7 | rule |
| I10 | State the inferred question. | archived/workflow/playbooks-v1/investigation.md:9-10 | step |
| I11 | Use the `how` skill for execution facts. | archived/workflow/playbooks-v1/investigation.md:9-10 | routing |
| I12 | Use the `why` skill for rationale. | archived/workflow/playbooks-v1/investigation.md:9-10 | routing |
| I13 | Give `agent:source-investigator` runtime exploration with the `how` skill or rationale investigation with the `why` skill. | archived/workflow/playbooks-v1/investigation.md:10-12 | routing |
| I14 | Give `agent:source-investigator` its source angle. | archived/workflow/playbooks-v1/investigation.md:11-12 | step |
| I15 | Assign change-impact to `agent:impact-investigator` when needed. | archived/workflow/playbooks-v1/investigation.md:13-14 | qualifier |
| I16 | Use the `change-impact` skill for change-impact. | archived/workflow/playbooks-v1/investigation.md:13-14 | routing |
| I17 | Investigate only missing facts. | archived/workflow/playbooks-v1/investigation.md:15-16 | qualifier |
| I18 | Reuse current findings. | archived/workflow/playbooks-v1/investigation.md:15-16 | step |
| I19 | Return evidence and gaps. | archived/workflow/playbooks-v1/investigation.md:15-16 | step |
| I20 | The coordinator assigns additional source angles only when needed. | archived/workflow/playbooks-v1/investigation.md:15-16 | qualifier |
| I21 | Prove the pivotal claim with existing code or authorized read-only observation where practical. | archived/workflow/playbooks-v1/investigation.md:17-19 | qualifier |
| I22 | Distinguish source evidence, runtime evidence, inference, and missing information. | archived/workflow/playbooks-v1/investigation.md:17-19 | step |
| I23 | Read supplied findings. | archived/workflow/playbooks-v1/investigation.md:20-22 | step |
| I24 | Use explanation with the `how` skill for runtime understanding. | archived/workflow/playbooks-v1/investigation.md:20-22 | routing |
| I25 | Use rationale synthesis with the `why` skill for rationale synthesis. | archived/workflow/playbooks-v1/investigation.md:20-22 | routing |
| I26 | Use confidence guidance with the `why` skill for historical claims. | archived/workflow/playbooks-v1/investigation.md:21-22 | routing |
| I27 | For a narrow question, the coordinator may combine investigation and synthesis in one worker. | archived/workflow/playbooks-v1/investigation.md:23 | exception |
| I28 | Give your judgment and its reasons. | archived/workflow/playbooks-v1/investigation.md:24-26 | step |
| I29 | For alternatives, compare consequences for the consumer. | archived/workflow/playbooks-v1/investigation.md:24-26 | qualifier |
| I30 | For alternatives, compare consequences for the maintainer. | archived/workflow/playbooks-v1/investigation.md:24-26 | qualifier |
| I31 | Say when the premise is wrong. | archived/workflow/playbooks-v1/investigation.md:24-26 | step |
| I32 | Agreement is not the goal. | archived/workflow/playbooks-v1/investigation.md:25-26 | qualifier |
| I33 | Return the cited answer to Workflow. | archived/workflow/playbooks-v1/investigation.md:27 | routing |
| I34 | Missing evidence returns to its investigator within budget. | archived/workflow/playbooks-v1/investigation.md:28-29 | qualifier |
| I35 | Contradictory evidence returns to its investigator within budget. | archived/workflow/playbooks-v1/investigation.md:28-29 | qualifier |
| I36 | Preserve uncertainty when the sources cannot settle it. | archived/workflow/playbooks-v1/investigation.md:28-29 | qualifier |
| I37 | Do not turn a gap into a confident conclusion. | archived/workflow/playbooks-v1/investigation.md:29 | rule |
| I38 | Return the answer. | archived/workflow/playbooks-v1/investigation.md:30 | step |
| I39 | If repair or design was also requested, carry these findings to that next phase. | archived/workflow/playbooks-v1/investigation.md:30-31 | qualifier |
| I40 | Investigation alone does not change code. | archived/workflow/playbooks-v1/investigation.md:31-32 | qualifier |
| I41 | Investigation alone does not change commitments. | archived/workflow/playbooks-v1/investigation.md:31-32 | qualifier |
| I42 | Investigation alone does not change delivery state. | archived/workflow/playbooks-v1/investigation.md:31-32 | qualifier |
| I43 | The reply includes the answer. | archived/workflow/playbooks-v1/investigation.md:34 | step |
| I44 | The reply includes evidence anchors. | archived/workflow/playbooks-v1/investigation.md:34 | step |
| I45 | The reply includes a recommendation when relevant. | archived/workflow/playbooks-v1/investigation.md:34 | qualifier |
| I46 | The reply includes remaining uncertainty. | archived/workflow/playbooks-v1/investigation.md:34 | step |
| I47 | Own this slice as `agent:workflow-coordinator`. | archived/workflow/playbooks-v1/session-pickup.md:3 | routing |
| I48 | Workflow owns the human conversation. | archived/workflow/playbooks-v1/session-pickup.md:3 | rule |
| I49 | Use the `coordination-policy` skill for actual worker dispatch. | archived/workflow/playbooks-v1/session-pickup.md:4-5 | routing |
| I50 | Use the `coordination-policy` skill for bounded methods. | archived/workflow/playbooks-v1/session-pickup.md:4-5 | routing |
| I51 | Use the `coordination-policy` skill for independent gates. | archived/workflow/playbooks-v1/session-pickup.md:4-5 | routing |
| I52 | Use the `coordination-policy` skill for repair routing. | archived/workflow/playbooks-v1/session-pickup.md:4-5 | routing |
| I53 | Use the `coordination-policy` skill for stop/checkpoint handback. | archived/workflow/playbooks-v1/session-pickup.md:4-5 | routing |
| I54 | Recover prior intent. | archived/workflow/playbooks-v1/session-pickup.md:7 | step |
| I55 | Reconcile live state and evidence. | archived/workflow/playbooks-v1/session-pickup.md:7 | step |
| I56 | Resume the first incomplete gate. | archived/workflow/playbooks-v1/session-pickup.md:7 | step |
| I57 | Use when relevant prior state is missing from the conversation. | archived/workflow/playbooks-v1/session-pickup.md:8 | qualifier |
| I58 | Use the `recall` skill with the supplied trail, workspace-scoped history, or branch. | archived/workflow/playbooks-v1/session-pickup.md:10-11 | routing |
| I59 | Read recent state first. | archived/workflow/playbooks-v1/session-pickup.md:11 | step |
| I60 | Read decision anchors after recent state. | archived/workflow/playbooks-v1/session-pickup.md:11 | step |
| I61 | Do not search unrelated private conversations. | archived/workflow/playbooks-v1/session-pickup.md:11-12 | rule |
| I62 | Compare intended and actual work: Git base/head. | archived/workflow/playbooks-v1/session-pickup.md:13-14 | step |
| I63 | Compare intended and actual work: dirty files. | archived/workflow/playbooks-v1/session-pickup.md:13-14 | step |
| I64 | Compare intended and actual work: Tasks. | archived/workflow/playbooks-v1/session-pickup.md:13-14 | step |
| I65 | Compare intended and actual work: Specs. | archived/workflow/playbooks-v1/session-pickup.md:13-14 | step |
| I66 | Compare intended and actual work: PRs. | archived/workflow/playbooks-v1/session-pickup.md:13-14 | step |
| I67 | Compare intended and actual work: running workers. | archived/workflow/playbooks-v1/session-pickup.md:13-14 | step |
| I68 | Preserve prior decisions. | archived/workflow/playbooks-v1/session-pickup.md:14-15 | rule |
| I69 | Verify consequential claims against the current artifact and conditions. | archived/workflow/playbooks-v1/session-pickup.md:14-15 | qualifier |
| I70 | Return missing history to the investigator. | archived/workflow/playbooks-v1/session-pickup.md:15-16 | routing |
| I71 | Return stale proof to the coordinator for the relevant checker. | archived/workflow/playbooks-v1/session-pickup.md:15-16 | routing |
| I72 | Do not repair work here. | archived/workflow/playbooks-v1/session-pickup.md:16 | rule |
| I73 | Do not restart work here. | archived/workflow/playbooks-v1/session-pickup.md:16 | rule |
| I74 | Separate complete evidence. | archived/workflow/playbooks-v1/session-pickup.md:17-18 | step |
| I75 | Separate stale evidence. | archived/workflow/playbooks-v1/session-pickup.md:17-18 | step |
| I76 | Separate pending evidence. | archived/workflow/playbooks-v1/session-pickup.md:17-18 | step |
| I77 | Separate unavailable evidence. | archived/workflow/playbooks-v1/session-pickup.md:17-18 | step |
| I78 | State the first incomplete gate. | archived/workflow/playbooks-v1/session-pickup.md:17-18 | step |
| I79 | Do not repeat valid reproduction merely to orient yourself. | archived/workflow/playbooks-v1/session-pickup.md:18 | qualifier |
| I80 | Do not repeat valid design merely to orient yourself. | archived/workflow/playbooks-v1/session-pickup.md:18 | qualifier |
| I81 | Recover the current grant from the conversation. | archived/workflow/playbooks-v1/session-pickup.md:19-20 | step |
| I82 | Recover the stop boundary from the conversation. | archived/workflow/playbooks-v1/session-pickup.md:19-20 | step |
| I83 | A briefing-only request returns a briefing. | archived/workflow/playbooks-v1/session-pickup.md:20 | exception |
| I84 | An authorized continuation resumes its matching playbook without another routine go. | archived/workflow/playbooks-v1/session-pickup.md:20-21 | qualifier |
| I85 | Give replacements consolidated scope. | archived/workflow/playbooks-v1/session-pickup.md:22-23 | step |
| I86 | Give replacements constraints. | archived/workflow/playbooks-v1/session-pickup.md:22-23 | step |
| I87 | Give replacements upstream findings. | archived/workflow/playbooks-v1/session-pickup.md:22-23 | step |
| I88 | Never assume an old agent ID is still alive. | archived/workflow/playbooks-v1/session-pickup.md:23 | rule |
| I89 | The selected workflow owns all work after this handoff. | archived/workflow/playbooks-v1/session-pickup.md:23-24 | rule |
| I90 | Use its phases as the same playbook owner. | archived/workflow/playbooks-v1/session-pickup.md:24 | routing |
| I91 | Do not add a manager for the handoff. | archived/workflow/playbooks-v1/session-pickup.md:24 | rule |
| I92 | The reply includes inherited state. | archived/workflow/playbooks-v1/session-pickup.md:26 | step |
| I93 | The reply includes what remains valid. | archived/workflow/playbooks-v1/session-pickup.md:26 | step |
| I94 | The reply includes the resume gate. | archived/workflow/playbooks-v1/session-pickup.md:26 | step |
| I95 | The reply includes the current revision. | archived/workflow/playbooks-v1/session-pickup.md:26 | step |
| I96 | The reply includes remaining choices. | archived/workflow/playbooks-v1/session-pickup.md:26 | step |