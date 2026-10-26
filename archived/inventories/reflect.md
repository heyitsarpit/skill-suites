# Inventory: reflect

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Set the skill name to `reflect`. | `suites/workflow/reflect/SKILL.md:2` | definition |
| I2 | Set the skill kind to `procedure`. | `suites/workflow/reflect/SKILL.md:7-8` | definition |
| I3 | Review the active session through Judgment, Tooling, and Divergent lenses. | `suites/workflow/reflect/SKILL.md:4-6` | rule |
| I4 | Surface durable lessons and propose targeted existing-skill edits or structural enforcement. | `suites/workflow/reflect/SKILL.md:4-6` | rule |
| I5 | Invoke when the user says "reflect". | `suites/workflow/reflect/SKILL.md:5-6, 17` | rule |
| I6 | Invoke when the user requests a retrospective on meaningful work. | `suites/workflow/reflect/SKILL.md:17` | rule |
| I7 | Skip trivial, off-topic, or already-covered conversations where the agent followed the guidance. | `suites/workflow/reflect/SKILL.md:18` | exception |
| I8 | One-offs are not learnings. | `suites/workflow/reflect/SKILL.md:19` | rule |
| I9 | Use the supplied target session identity, transcript, or digest. | `suites/workflow/reflect/SKILL.md:25` | step |
| I10 | Verify the supplied target session identity. | `suites/workflow/reflect/SKILL.md:25` | step |
| I11 | For direct invocation, use the active session. | `suites/workflow/reflect/SKILL.md:26` | qualifier |
| I12 | Read through the available history interface or supplied transcript location. | `suites/workflow/reflect/SKILL.md:26-27` | step |
| I13 | Do not search unrelated projects' chats. | `suites/workflow/reflect/SKILL.md:27` | rule |
| I14 | If the active transcript is unavailable, pass a tight session digest with decisions, corrections, tool evidence, and source locations. | `suites/workflow/reflect/SKILL.md:28-29` | exception |
| I15 | If the active transcript is unavailable, mark missing evidence. | `suites/workflow/reflect/SKILL.md:28-29` | exception |
| I16 | If the active transcript is unavailable, do not reconstruct tool use from memory. | `suites/workflow/reflect/SKILL.md:28-29` | exception |
| I17 | For material project-record gaps or contract findings, use `policy-records` to identify the affected record. | `suites/workflow/reflect/SKILL.md:31` | routing |
| I18 | Only reusable working-method lessons become skill proposals. | `suites/workflow/reflect/SKILL.md:32` | rule |
| I19 | Spawn three independent read-only reviewers with the transcript and referenced local context. | `suites/workflow/reflect/SKILL.md:36` | step |
| I20 | Use the Judgment lens and its `judgment-reviewer.md` prompt template. | `suites/workflow/reflect/SKILL.md:38-41` | routing |
| I21 | Use the Tooling lens and its `tooling-reviewer.md` prompt template. | `suites/workflow/reflect/SKILL.md:38-42` | routing |
| I22 | Use the Divergent lens and its `divergent-reviewer.md` prompt template. | `suites/workflow/reflect/SKILL.md:38-43` | routing |
| I23 | Pass each template verbatim, substituting the transcript path or digest where marked. | `suites/workflow/reflect/SKILL.md:44` | step |
| I24 | Reviewers return findings. | `suites/workflow/reflect/SKILL.md:45` | rule |
| I25 | Reviewers do not apply findings. | `suites/workflow/reflect/SKILL.md:45` | rule |
| I26 | For substantive learning proposals, pass the evidence, attempted approach, correction, and scope to `reflect`. | `suites/workflow/reflect/SKILL.md:49-53` | step |
| I27 | The synthesizer identifies the thinking gap and proposes guidance. | `suites/workflow/reflect/SKILL.md:50-53` | rule |
| I28 | Give one synthesizer `synthesizer.md`, the full reviewer outputs, any derived guidance, and read access needed to spot-check citations and target skills. | `suites/workflow/reflect/SKILL.md:55-56` | step |
| I29 | The synthesizer returns Accepted / Rejected / Backlog. | `suites/workflow/reflect/SKILL.md:57` | rule |
| I30 | Project findings in Backlog name the affected record and unresolved implication. | `suites/workflow/reflect/SKILL.md:58-59` | rule |
| I31 | Project findings in Backlog are not treated as accepted skill edits. | `suites/workflow/reflect/SKILL.md:58-59` | rule |
| I32 | Project findings in Backlog are not automatically written to that record. | `suites/workflow/reflect/SKILL.md:58-59` | rule |
| I33 | Assess Accepted for structural enforcement. | `suites/workflow/reflect/SKILL.md:63-64` | step |
| I34 | Move an item to Backlog when a lint, script, flag, or runtime check would enforce it more reliably. | `suites/workflow/reflect/SKILL.md:63-64` | condition |
| I35 | Use `principle-enforce-with-structure`. | `suites/workflow/reflect/SKILL.md:64` | routing |
| I36 | Before applying Accepted edits, present the full Accepted / Rejected / Backlog output. | `suites/workflow/reflect/SKILL.md:68-69` | step |
| I37 | Before applying Accepted edits, wait for explicit approval unless the user already authorized those concrete changes. | `suites/workflow/reflect/SKILL.md:68-69` | exception |
| I38 | The user picks the subset. | `suites/workflow/reflect/SKILL.md:70` | rule |
| I39 | The user may redirect routing. | `suites/workflow/reflect/SKILL.md:70` | qualifier |
| I40 | Do not auto-apply retrospective proposals. | `suites/workflow/reflect/SKILL.md:70` | rule |
| I41 | Keep Backlog in the response. | `suites/workflow/reflect/SKILL.md:71` | rule |
| I42 | File Backlog only when the user authorizes a destination. | `suites/workflow/reflect/SKILL.md:71` | condition |
| I43 | Use `policy-writing` before composing or adapting approved skill prose edits. | `suites/workflow/reflect/SKILL.md:72` | routing |
| I44 | Follow the item's Routing. | `suites/workflow/reflect/SKILL.md:73` | step |
| I45 | For a trivial existing-skill edit, tighten the sentence or correct the stale fact. | `suites/workflow/reflect/SKILL.md:75-76` | example |
| I46 | For a substantive existing-skill edit, apply the approved model and evidence in the owning package. | `suites/workflow/reflect/SKILL.md:77` | example |
| I47 | For `tune routing: <skill path>`, improve its description or the invoking procedure's routing. | `suites/workflow/reflect/SKILL.md:78` | example |
| I48 | For `tune routing: <skill path>`, preserve explicit-only invocation policy. | `suites/workflow/reflect/SKILL.md:79` | example |
| I49 | For `tune routing: <skill path>`, a missed call does not authorize automatic loading. | `suites/workflow/reflect/SKILL.md:79` | qualifier |
| I50 | For `new skill: <kebab-name>`, use the approved model, trigger, and rationale. | `suites/workflow/reflect/SKILL.md:80` | example |
| I51 | Run the environment's skill validator on every touched skill when available. | `suites/workflow/reflect/SKILL.md:82` | condition |
| I52 | Check references. | `suites/workflow/reflect/SKILL.md:83` | step |
| I53 | Check invocation policy. | `suites/workflow/reflect/SKILL.md:83` | step |
| I54 | Behavioral changes need a realistic case, not just frontmatter validation. | `suites/workflow/reflect/SKILL.md:83-84` | qualifier |
| I55 | Report using a short list with no preamble. | `suites/workflow/reflect/SKILL.md:88` | rule |
| I56 | Report edits applied as the skill path and what changed, one line each. | `suites/workflow/reflect/SKILL.md:90` | rule |
| I57 | Report new skills created as the skill path, one line each. | `suites/workflow/reflect/SKILL.md:91` | rule |
| I58 | New skills created are rare. | `suites/workflow/reflect/SKILL.md:91` | qualifier |
| I59 | Report Backlog as suggested mechanisms, distinguishing proposals from any authorized filed items. | `suites/workflow/reflect/SKILL.md:92` | rule |
| I60 | Report each rejected finding under Dropped. | `suites/workflow/reflect/SKILL.md:93` | rule |
| I61 | Include the synthesizer's reason for each dropped finding. | `suites/workflow/reflect/SKILL.md:93` | rule |
| I62 | Report checks performed and their limits under Verification. | `suites/workflow/reflect/SKILL.md:94` | rule |
| I63 | The `derive-guidance` content is verbatim content of the archived package. | `suites/workflow/reflect/SKILL.md:96-99` | definition |
| I64 | A later rewrite integrates the `derive-guidance` content. | `suites/workflow/reflect/SKILL.md:98-99` | qualifier |
| I65 | Use `policy-writing` before drafting or revising prose. | `suites/workflow/reflect/SKILL.md:100` | routing |
| I66 | Find what was missing in the thinking. | `suites/workflow/reflect/SKILL.md:102-105` | step |
| I67 | Build the mental model that explains the learning. | `suites/workflow/reflect/SKILL.md:104-105` | step |
| I68 | Propose the principle or procedure that makes the improved thinking reusable. | `suites/workflow/reflect/SKILL.md:104-105` | step |
| I69 | Read the learning, evidence, attempted approach, and correction. | `suites/workflow/reflect/SKILL.md:107-110` | step |
| I70 | Name the mistaken assumption or missing relationship that led to the failure. | `suites/workflow/reflect/SKILL.md:109-110` | step |
| I71 | Check existing guidance: was understanding missing, or was a clear instruction not followed? | `suites/workflow/reflect/SKILL.md:111` | step |
| I72 | Explain how the relevant parts relate. | `suites/workflow/reflect/SKILL.md:113-117` | step |
| I73 | Explain why the old approach failed. | `suites/workflow/reflect/SKILL.md:115` | step |
| I74 | State what the model changes about the next decision. | `suites/workflow/reflect/SKILL.md:116` | step |
| I75 | Preserve the model's conditions and exceptions. | `suites/workflow/reflect/SKILL.md:116` | rule |
| I76 | Check the model against the original failure. | `suites/workflow/reflect/SKILL.md:117` | step |
| I77 | Check the model against a different case. | `suites/workflow/reflect/SKILL.md:117` | step |
| I78 | Expose unsupported generalizations. | `suites/workflow/reflect/SKILL.md:117` | step |
| I79 | Propose a principle for reusable judgment, or a procedure for a repeatable sequence with a result. | `suites/workflow/reflect/SKILL.md:119-123` | definition |
| I80 | Build on existing principles. | `suites/workflow/reflect/SKILL.md:121-125` | rule |
| I81 | Link existing procedures where relevant. | `suites/workflow/reflect/SKILL.md:122` | condition |
| I82 | Propose changes to those principles or procedures when the learning exposes a gap. | `suites/workflow/reflect/SKILL.md:123` | condition |
| I83 | Improve an existing owner when it already covers the model. | `suites/workflow/reflect/SKILL.md:124` | condition |
| I84 | Resolve conflicting rules explicitly. | `suites/workflow/reflect/SKILL.md:124` | rule |
| I85 | Use `policy-records` to shape prescriptions. | `suites/workflow/reflect/SKILL.md:125` | routing |
| I86 | Use `principle-enforce-with-structure` to shape prescriptions. | `suites/workflow/reflect/SKILL.md:125` | routing |
| I87 | Preserve human intent and Plan/Spec/Task ownership. | `suites/workflow/reflect/SKILL.md:126` | rule |
| I88 | Prefer structural enforcement for recurring rules. | `suites/workflow/reflect/SKILL.md:127` | qualifier |
| I89 | Keep prose for judgment. | `suites/workflow/reflect/SKILL.md:127` | rule |
| I90 | If existing guidance was sufficient, explain the application failure instead of adding another rule. | `suites/workflow/reflect/SKILL.md:128` | condition |
| I91 | Make the prescription explicit, simple and short. | `suites/workflow/reflect/SKILL.md:130-135` | rule |
| I92 | For procedures, name inputs. | `suites/workflow/reflect/SKILL.md:133` | rule |
| I93 | For procedures, name permitted writes. | `suites/workflow/reflect/SKILL.md:133` | rule |
| I94 | For procedures, name output locations. | `suites/workflow/reflect/SKILL.md:133` | rule |
| I95 | For procedures, name actions. | `suites/workflow/reflect/SKILL.md:133` | rule |
| I96 | For procedures, name completion criteria. | `suites/workflow/reflect/SKILL.md:133` | rule |
| I97 | Resolve paths and commands from project files. | `suites/workflow/reflect/SKILL.md:134` | rule |
| I98 | Report missing prerequisites. | `suites/workflow/reflect/SKILL.md:134` | rule |
| I99 | Do not invent prerequisites. | `suites/workflow/reflect/SKILL.md:134` | rule |
| I100 | Return the thinking gap, corrected mental model, supporting evidence, and proposed guidance. | `suites/workflow/reflect/SKILL.md:135` | rule |
| I101 | Name the proposal's owner. | `suites/workflow/reflect/SKILL.md:136` | rule |
| I102 | Name the proposal's trigger. | `suites/workflow/reflect/SKILL.md:136` | rule |
| I103 | Keep the proposal distinct from an accepted rule. | `suites/workflow/reflect/SKILL.md:136` | rule |
| I104 | The `automate-me` content is verbatim content of the archived package. | `suites/workflow/reflect/SKILL.md:138-141` | definition |
| I105 | A later rewrite integrates the `automate-me` content. | `suites/workflow/reflect/SKILL.md:140-141` | qualifier |
| I106 | Use `policy-writing` before drafting or revising prose. | `suites/workflow/reflect/SKILL.md:142` | routing |
| I107 | Turn the user's working preferences into one concise mode skill. | `suites/workflow/reflect/SKILL.md:144-147` | rule |
| I108 | Update an existing mode before creating another. | `suites/workflow/reflect/SKILL.md:146-147` | rule |
| I109 | Preserve project contracts and the user's control over scope. | `suites/workflow/reflect/SKILL.md:146-147` | rule |
| I110 | Inspect established skill locations for the requested personal mode. | `suites/workflow/reflect/SKILL.md:149-154` | step |
| I111 | Read the requested personal mode's `SKILL.md` and invocation settings. | `suites/workflow/reflect/SKILL.md:151-154` | step |
| I112 | Name the files to create or edit. | `suites/workflow/reflect/SKILL.md:152` | step |
| I113 | For a new mode, resolve its name and destination from the request or supported harness location. | `suites/workflow/reflect/SKILL.md:153-154` | condition |
| I114 | Ask for missing choices. | `suites/workflow/reflect/SKILL.md:154` | condition |
| I115 | Do not invent a personal identifier or installation path. | `suites/workflow/reflect/SKILL.md:154` | rule |
| I116 | Read explicit requests and corrections before mining history. | `suites/workflow/reflect/SKILL.md:155-161` | step |
| I117 | Name the workspace, history source, and time window. | `suites/workflow/reflect/SKILL.md:156` | step |
| I118 | For updates, inspect history since the last known mode edit. | `suites/workflow/reflect/SKILL.md:156-157` | condition |
| I119 | Otherwise use the last two weeks unless the user specifies another window. | `suites/workflow/reflect/SKILL.md:157` | threshold |
| I120 | Use the active workspace unless the user requests a broader scope. | `suites/workflow/reflect/SKILL.md:158` | condition |
| I121 | Search only that scope using the available history interface or supplied transcripts. | `suites/workflow/reflect/SKILL.md:159-161` | rule |
| I122 | For large histories, search disjoint slices. | `suites/workflow/reflect/SKILL.md:160` | condition |
| I123 | For large histories, retain evidence pointers and uncertainty. | `suites/workflow/reflect/SKILL.md:160` | condition |
| I124 | If history is unavailable, use supplied preferences. | `suites/workflow/reflect/SKILL.md:161` | exception |
| I125 | If history is unavailable, report the gap. | `suites/workflow/reflect/SKILL.md:161` | exception |
| I126 | Group relevant findings by response style, delegation, verification, code/prose conventions, or delivery. | `suites/workflow/reflect/SKILL.md:162-167` | step |
| I127 | Include only categories with actual rules. | `suites/workflow/reflect/SKILL.md:164` | qualifier |
| I128 | Keep explicit preferences. | `suites/workflow/reflect/SKILL.md:165-167` | rule |
| I129 | Treat inferred patterns as proposals. | `suites/workflow/reflect/SKILL.md:165-167` | rule |
| I130 | Require independent occurrences across at least two conversations for inferred patterns. | `suites/workflow/reflect/SKILL.md:165` | threshold |
| I131 | Do not promote an isolated incident into a standing rule. | `suites/workflow/reflect/SKILL.md:165` | rule |
| I132 | Ask one round about unresolved preferences or contradictions. | `suites/workflow/reflect/SKILL.md:166` | threshold |
| I133 | Reuse answers already given. | `suites/workflow/reflect/SKILL.md:166` | rule |
| I134 | Confirm inferred preferences with the user before adding them as rules. | `suites/workflow/reflect/SKILL.md:167` | step |
| I135 | State concrete actions and conditions. | `suites/workflow/reflect/SKILL.md:168-178` | rule |
| I136 | Write the chosen mode's `SKILL.md` and supported invocation settings. | `suites/workflow/reflect/SKILL.md:168-170` | step |
| I137 | Edit only the named files. | `suites/workflow/reflect/SKILL.md:169` | rule |
| I138 | Preserve rules the user has not changed. | `suites/workflow/reflect/SKILL.md:170` | rule |
| I139 | Invoke required skills by registered name instead of copying their methods. | `suites/workflow/reflect/SKILL.md:171` | rule |
| I140 | Keep path links for the mode's own references. | `suites/workflow/reflect/SKILL.md:172` | rule |
| I141 | Keep transcript details out of the mode. | `suites/workflow/reflect/SKILL.md:172-173` | rule |
| I142 | Put evidence pointers in the review summary. | `suites/workflow/reflect/SKILL.md:173` | rule |
| I143 | Do not copy another person's preferences. | `suites/workflow/reflect/SKILL.md:173` | rule |
| I144 | Trigger on the mode name or a request to work in that style. | `suites/workflow/reflect/SKILL.md:174-175` | rule |
| I145 | Do not trigger on generic engineering tasks. | `suites/workflow/reflect/SKILL.md:174` | exception |
| I146 | Use supported frontmatter. | `suites/workflow/reflect/SKILL.md:175-176` | rule |
| I147 | Keep invocation explicit unless the user requests otherwise. | `suites/workflow/reflect/SKILL.md:175` | condition |
| I148 | Check frontmatter. | `suites/workflow/reflect/SKILL.md:176-178` | step |
| I149 | Check local links. | `suites/workflow/reflect/SKILL.md:176` | step |
| I150 | Check invocation settings. | `suites/workflow/reflect/SKILL.md:176` | step |
| I151 | Check placeholders. | `suites/workflow/reflect/SKILL.md:176` | step |
| I152 | Return file paths, changed preferences, evidence pointers, unresolved choices, and the draft. | `suites/workflow/reflect/SKILL.md:177` | rule |
| I153 | Revise from user feedback. | `suites/workflow/reflect/SKILL.md:178` | step |
| I154 | Distinguish a saved file from verified loading in the target harness. | `suites/workflow/reflect/SKILL.md:178` | rule |
| I155 | For model-setting changes, use `setup-workflow` only when requested. | `suites/workflow/reflect/SKILL.md:180-181` | condition |
| I156 | For an engineering lesson needing a new mental model, use `reflect`. | `suites/workflow/reflect/SKILL.md:182-183` | routing |
| I157 | This procedure captures personal conventions. | `suites/workflow/reflect/SKILL.md:182-183` | definition |
| I158 | This procedure does not diagnose a missing engineering principle. | `suites/workflow/reflect/SKILL.md:182-183` | exception |