# Inventory: policy-records

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Keep Plans, Specs, and Tasks aligned with agreed user intent and material coworker findings. | policy-records.md:4 | rule |
| I2 | Apply when consequential decisions, contracts, acceptance, or evidence change. | policy-records.md:5 | qualifier |
| I3 | Route updates to the skill that owns the affected record. | policy-records.md:5-6 | routing |
| I4 | Keep Plans, Specs, and Tasks aligned with agreed user intent and material findings from coworkers. | policy-records.md:13 | rule |
| I5 | Treat Plans, Specs, and Tasks as purpose-specific collaboration records. | policy-records.md:14 | definition |
| I6 | Do not treat Plans, Specs, and Tasks as a general memory dump. | policy-records.md:14 | rule |
| I7 | Apply when a finding changes a consequential commitment. | policy-records.md:16 | qualifier |
| I8 | Apply when a finding exposes a conflict. | policy-records.md:16 | qualifier |
| I9 | Apply when a finding invalidates relied-on evidence. | policy-records.md:16-17 | qualifier |
| I10 | Apply when a finding leaves material work unresolved for the next coworker. | policy-records.md:17 | qualifier |
| I11 | Routine activity does not need recording merely because it occurred. | policy-records.md:17-18 | exception |
| I12 | Direct explanations do not need recording merely because they occurred. | policy-records.md:18 | exception |
| I13 | Record outcomes in a Plan. | policy-records.md:20-22 | definition |
| I14 | Record decisions in a Plan. | policy-records.md:22 | definition |
| I15 | Record reasons in a Plan. | policy-records.md:22 | definition |
| I16 | Record constraints in a Plan. | policy-records.md:22 | definition |
| I17 | Record open choices in a Plan. | policy-records.md:22 | definition |
| I18 | Route Plan updates to `to-plan`. | policy-records.md:22 | routing |
| I19 | Record behavioral requirements in a Spec. | policy-records.md:23 | definition |
| I20 | Record invariants in a Spec. | policy-records.md:23 | definition |
| I21 | Record test obligations in a Spec. | policy-records.md:23 | definition |
| I22 | Route Spec updates to `to-spec`. | policy-records.md:23 | routing |
| I23 | Record scope in a Task. | policy-records.md:24 | definition |
| I24 | Record acceptance in a Task. | policy-records.md:24 | definition |
| I25 | Record findings in a Task. | policy-records.md:24 | definition |
| I26 | Record evidence in a Task. | policy-records.md:24 | definition |
| I27 | Route Task updates to `to-task`, `execute-task`, or `hillclimb`. | policy-records.md:24 | routing |
| I28 | `to-task` creates work. | policy-records.md:26 | routing |
| I29 | `to-task` decomposes work. | policy-records.md:26 | routing |
| I30 | Existing Task updates belong to the owning procedure. | policy-records.md:26 | routing |
| I31 | `execute-task` is an example of an owning procedure. | policy-records.md:26-27 | example |
| I32 | `hillclimb` is an example of an owning procedure. | policy-records.md:27 | example |
| I33 | `workflow-cli` supplies file mechanics. | policy-records.md:27 | routing |
| I34 | `workflow-cli` does not choose what to record. | policy-records.md:27 | rule |
| I35 | When coding, review, or exploration leads an agent to propose a material change to recorded intent, prefix the affected prose with `agent-proposed:`. | policy-records.md:29-30 | qualifier |
| I36 | Use `agent-proposed:` for Spec guarantees. | policy-records.md:30 | rule |
| I37 | Use `agent-proposed:` especially for invariants. | policy-records.md:30 | qualifier |
| I38 | Use `agent-proposed:` for the rarer changes to Plan direction. | policy-records.md:30-31 | qualifier |
| I39 | Use `agent-proposed:` for the rarer changes to Plan decisions. | policy-records.md:31 | qualifier |
| I40 | Routine Spec details need no marker. | policy-records.md:32 | exception |
| I41 | Tasks need no marker. | policy-records.md:32 | exception |
| I42 | The marker lets humans quickly distinguish agent proposals from their own decisions. | policy-records.md:33 | rule |
| I43 | Human review is not required for provisional work to continue within agreed intent. | policy-records.md:34 | exception |
| I44 | The marker does not override explicit human commitments. | policy-records.md:35 | rule |
| I45 | Later agents must not treat marked proposals as human-approved. | policy-records.md:36 | rule |
| I46 | Later agents must not treat marked proposals as beyond reconsideration. | policy-records.md:36 | rule |
| I47 | Remove the marker when the human accepts the proposal. | policy-records.md:37 | qualifier |
| I48 | Read the relevant commitments. | policy-records.md:41 | step |
| I49 | Read prior evidence. | policy-records.md:41 | step |
| I50 | Verify material historical claims against current code and conditions. | policy-records.md:41-42 | step |
| I51 | Account for records being stale or incomplete. | policy-records.md:42 | qualifier |
| I52 | Compare before recording. | policy-records.md:43 | step |
| I53 | Separate an implementation defect from a missing contract. | policy-records.md:43-44 | step |
| I54 | Separate an implementation defect from a stale mechanism. | policy-records.md:44 | step |
| I55 | Separate an implementation defect from a changed decision. | policy-records.md:44 | step |
| I56 | Separate facts, hypotheses, proposals, and agreed changes. | policy-records.md:44 | step |
| I57 | Surface conflicts. | policy-records.md:45 | step |
| I58 | Objective-level choices remain with the human. | policy-records.md:45 | rule |
| I59 | Route each change to its owner. | policy-records.md:46 | routing |
| I60 | Use the table when routing each change to its owner. | policy-records.md:46 | routing |
| I61 | Preserve stable IDs. | policy-records.md:46-47 | rule |
| I62 | Reference commitments rather than copying them. | policy-records.md:47 | rule |
| I63 | The procedure that owns the record reconciles findings. | policy-records.md:47-48 | routing |
| I64 | Serialize writes to the same shared artifact. | policy-records.md:48 | rule |
| I65 | Keep the useful remainder. | policy-records.md:49 | step |
| I66 | Record only material reasoning that belongs in that file. | policy-records.md:49-50 | rule |
| I67 | Record only evidence and its limits that belong in that file. | policy-records.md:50 | rule |
| I68 | Record only open work that belongs in that file. | policy-records.md:50 | rule |
| I69 | Preserve reasons for reversals. | policy-records.md:50 | rule |
| I70 | Invalidate affected evidence. | policy-records.md:50 | rule |
| I71 | Do not repeat the conversation. | policy-records.md:51 | rule |
| I72 | Do not repeat routine steps. | policy-records.md:51 | rule |
| I73 | Do not repeat another record's contents. | policy-records.md:51 | rule |
| I74 | Treat a root cause as evidence. | policy-records.md:53 | definition |
| I75 | Do not treat a root cause automatically as an invariant. | policy-records.md:53 | qualifier |
| I76 | If code violates an existing guarantee, repair enforcement. | policy-records.md:53-54 | qualifier |
| I77 | If a consequential guarantee is missing, propose the required property through `to-spec`. | policy-records.md:54-55 | qualifier |
| I78 | If a consequential guarantee is missing, propose its authority through `to-spec`. | policy-records.md:54-55 | qualifier |
| I79 | Updating a mechanism does not authorize weakening the guarantee. | policy-records.md:55 | rule |
| I80 | Missing artifacts do not force the full workflow for a small repair. | policy-records.md:57 | exception |
| I81 | Missing artifacts do not force the full workflow for a direct explanation. | policy-records.md:57 | exception |
| I82 | Surface material findings when artifact edits are outside your assignment. | policy-records.md:58 | qualifier |
| I83 | Keep project findings in project records. | policy-records.md:59 | rule |
| I84 | Only reusable working-method lessons may inform `reflect`. | policy-records.md:59 | qualifier |