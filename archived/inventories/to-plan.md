# Inventory: to-plan

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Read and maintain spec-lang Plans as understanding develops. | to-plan.md:4 | rule |
| I2 | Use Plans to place outcomes, decisions, constraints, verification targets, and questions in their owning Plans. | to-plan.md:4-5 | rule |
| I3 | Detect conflicts before writing. | to-plan.md:6 | rule |
| I4 | Apply `policy-writing` before drafting or revising prose. | to-plan.md:13 | routing |
| I5 | Record material understanding when it crystallises. | to-plan.md:17 | rule |
| I6 | Do not start another interview. | to-plan.md:17 | rule |
| I7 | Do not invent answers. | to-plan.md:17 | rule |
| I8 | Use concise, concrete prose. | to-plan.md:18 | rule |
| I9 | Run from the project root. | to-plan.md:18 | rule |
| I10 | Use command help for unfamiliar CLI syntax. | to-plan.md:18-19 | rule |
| I11 | Inspect `workflow/plans/` first. | to-plan.md:23 | step |
| I12 | Inspect `workflow/spec.index` first. | to-plan.md:23 | step |
| I13 | If either is missing, run `workflow init`. | to-plan.md:23 | exception |
| I14 | Read existing Plans before recording. | to-plan.md:24 | step |
| I15 | Match each proposed change to the goal and scope it governs. | to-plan.md:24 | step |
| I16 | The Plan matching the goal and scope is the change’s **owner**. | to-plan.md:25 | definition |
| I17 | Update the owner Plan. | to-plan.md:25 | rule |
| I18 | Create another Plan only for a distinct, independently useful scope. | to-plan.md:25 | qualifier |
| I19 | Several Plans may be needed. | to-plan.md:26 | qualifier |
| I20 | Do not invent a hierarchy. | to-plan.md:26 | rule |
| I21 | Do not duplicate shared decisions. | to-plan.md:26 | rule |
| I22 | Before writing, compare proposed understanding against relevant goals across affected Plans. | to-plan.md:28 | step |
| I23 | Before writing, compare proposed understanding against relevant outcomes across affected Plans. | to-plan.md:28 | step |
| I24 | Before writing, compare proposed understanding against relevant decisions across affected Plans. | to-plan.md:28 | step |
| I25 | Before writing, compare proposed understanding against relevant constraints across affected Plans. | to-plan.md:28 | step |
| I26 | Check meaning, not just matching words or IDs. | to-plan.md:29 | rule |
| I27 | If statements contradict, return the existing statement, its location, and the conflicting proposal to the user. | to-plan.md:29-30 | exception |
| I28 | Do not record the proposal as settled when it contradicts an existing statement. | to-plan.md:30-31 | exception |
| I29 | Do not silently overwrite an existing commitment. | to-plan.md:31 | exception |
| I30 | An unresolved conflict can be recorded as a question. | to-plan.md:31-32 | exception |
| I31 | Continue with unrelated settled material. | to-plan.md:32 | rule |
| I32 | If the user has already explicitly resolved the conflict, apply that resolution without asking again. | to-plan.md:34-35 | exception |
| I33 | Reconcile replaced decisions and their references in the same coherent edit batch. | to-plan.md:35 | rule |
| I34 | Record shared decisions once at their owner. | to-plan.md:37 | rule |
| I35 | Other Plans cite the owner. | to-plan.md:37-38 | rule |
| I36 | Other Plans record local implications. | to-plan.md:38 | rule |
| I37 | State which Plan owns each change. | to-plan.md:38 | rule |
| I38 | Return uncertainty changing scope, ownership, or agreed commitment to the user. | to-plan.md:38-39 | rule |
| I39 | If no goal is known, surface that gap. | to-plan.md:39 | exception |
| I40 | If no goal is known, do not invent one. | to-plan.md:39 | exception |
| I41 | Plans live at `workflow/plans/<id>.plan`. | to-plan.md:43 | definition |
| I42 | The header is `plan <id>`. | to-plan.md:43 | definition |
| I43 | The header uses the same ID as the Plan. | to-plan.md:43-44 | rule |
| I44 | `title` is required. | to-plan.md:43-44 | rule |
| I45 | An indented, nonempty `goal` is required. | to-plan.md:44 | rule |
| I46 | `status` is optional free text. | to-plan.md:44 | definition |
| I47 | Read a valid artifact or the syntax reference (`workflow-cli`) when unfamiliar. | to-plan.md:44-45 | routing |
| I48 | `goal` means objective, underlying problem, and context. | to-plan.md:49 | definition |
| I49 | `outcomes`, `O...`, mean consumer results: what must work. | to-plan.md:50 | definition |
| I50 | `decisions`, `D...`, mean chosen approaches, rationale, and alternatives. | to-plan.md:51 | definition |
| I51 | `verification`, `V...`, mean observable pass conditions for outcomes. | to-plan.md:52 | definition |
| I52 | `constraints`, `C...`, mean binding limits, invariants, and commitments. | to-plan.md:53 | definition |
| I53 | `questions`, `Q...`, mean unresolved choices or unknowns. | to-plan.md:54 | definition |
| I54 | Objects have a title. | to-plan.md:56 | definition |
| I55 | Objects have an optional indented description. | to-plan.md:56 | definition |
| I56 | Put scenarios in prose blocks. | to-plan.md:56-57 | rule |
| I57 | Put sources in prose blocks. | to-plan.md:56-57 | rule |
| I58 | Put notes in prose blocks. | to-plan.md:56-57 | rule |
| I59 | Put tables in prose blocks. | to-plan.md:56-57 | rule |
| I60 | Distinguish facts, assumptions, proposals, and agreed decisions. | to-plan.md:57 | rule |
| I61 | Use the supported format. | to-plan.md:58 | rule |
| I62 | Do not add schema fields. | to-plan.md:58 | rule |
| I63 | Do not prescribe a Plan lifecycle. | to-plan.md:58 | rule |
| I64 | Give each Verification entry its outcome reference. | to-plan.md:60 | rule |
| I65 | Give each Verification entry scenarios. | to-plan.md:60 | rule |
| I66 | Give each Verification entry pass conditions. | to-plan.md:60 | rule |
| I67 | Give each Verification entry executable check links. | to-plan.md:60 | rule |
| I68 | Decisions explain the approach. | to-plan.md:61 | definition |
| I69 | Decisions do not establish completion. | to-plan.md:61 | rule |
| I70 | Define expected results independently of implementation. | to-plan.md:61-62 | rule |
| I71 | Keep missing or pending checks visible. | to-plan.md:62 | rule |
| I72 | Together, Verification entries must cover each outcome’s intended scope. | to-plan.md:62-63 | threshold |
| I73 | Expose remaining verification gaps. | to-plan.md:63 | rule |
| I74 | Record actual runs and conditions in supported Task fields. | to-plan.md:64 | rule |
| I75 | Do not record actual runs and conditions in Plan status. | to-plan.md:64 | rule |
| I76 | Cite local owners with `@D3` or `@V1` in prose. | to-plan.md:66 | example |
| I77 | Cite cross-Plan owners with `@plan.Other.V1` in prose. | to-plan.md:66 | example |
| I78 | Verify that cited objects exist. | to-plan.md:66-67 | rule |
| I79 | Prose citations do not create enforced graph relationships. | to-plan.md:67 | qualifier |
| I80 | Supported `derives_from` provenance can reference Verification entries. | to-plan.md:67-68 | qualifier |
| I81 | Task `satisfies` targets Outcomes. | to-plan.md:68 | definition |
| I82 | Plans do not declare workflow relationships to Tasks or Specs. | to-plan.md:68-69 | rule |
| I83 | When an object’s identity is unchanged, update the owning passage. | to-plan.md:73 | exception |
| I84 | Preserve IDs. | to-plan.md:73-74 | rule |
| I85 | Preserve unrelated content. | to-plan.md:74 | rule |
| I86 | Add an object for a distinct concern. | to-plan.md:74 | rule |
| I87 | Do not renumber objects. | to-plan.md:74 | rule |
| I88 | Do not change a Q ID into a D ID. | to-plan.md:74-75 | rule |
| I89 | Maintain Verification procedures under the same ID while the target is unchanged. | to-plan.md:75 | qualifier |
| I90 | Maintain check links under the same ID while the target is unchanged. | to-plan.md:75 | qualifier |
| I91 | Changed agreed pass criteria require user agreement. | to-plan.md:76 | exception |
| I92 | Routine check mechanics need no approval. | to-plan.md:76 | exception |
| I93 | Record an answer in its owning decision, outcome, constraint, or supported prose. | to-plan.md:77-78 | rule |
| I94 | Find incoming references to the resolved question across Plans. | to-plan.md:78-79 | step |
| I95 | Find incoming references to the resolved question across Specs. | to-plan.md:78-79 | step |
| I96 | Find incoming references to the resolved question across Tasks. | to-plan.md:78-79 | step |
| I97 | Reconcile references and provenance before removing the question. | to-plan.md:79-80 | rule |
| I98 | A factual answer need not create a decision. | to-plan.md:80 | qualifier |
| I99 | Report out-of-scope reference edits with their locations. | to-plan.md:80-81 | rule |
| I100 | Defer removal until those references are reconciled. | to-plan.md:81 | rule |
| I101 | Keep unresolved questions. | to-plan.md:82 | rule |
| I102 | When a settled premise becomes invalid, create a new question with a fresh ID. | to-plan.md:82-83 | exception |
| I103 | Explain the changed premise. | to-plan.md:83 | rule |
| I104 | Preserve surviving IDs. | to-plan.md:83 | rule |
| I105 | Replace unadopted proposals in place. | to-plan.md:84 | rule |
| I106 | Do not present implementation choices as user-confirmed. | to-plan.md:84-85 | rule |
| I107 | For an agreed reversal of a binding decision, mark the old decision superseded. | to-plan.md:85 | exception |
| I108 | Cite the replacement decision. | to-plan.md:85-86 | rule |
| I109 | Add the replacement decision with its predecessor. | to-plan.md:86 | rule |
| I110 | Add the replacement decision with the reason. | to-plan.md:86 | rule |
| I111 | Reconcile affected Plans. | to-plan.md:87 | rule |
| I112 | Keep enough context to explain the choice. | to-plan.md:87-88 | rule |
| I113 | Do not keep a transcript. | to-plan.md:88 | rule |
| I114 | Do not keep a separate decision ledger. | to-plan.md:88 | rule |
| I115 | Run `workflow format PATH --write` for each changed artifact. | to-plan.md:90 | step |
| I116 | Substitute the artifact’s actual path for `PATH`. | to-plan.md:90 | qualifier |
| I117 | Then run `workflow check`. | to-plan.md:90-91 | step |
| I118 | Review the diff. | to-plan.md:91 | step |
| I119 | Check cross-Plan citations. | to-plan.md:91 | step |
| I120 | Report changed locations. | to-plan.md:91-92 | step |
| I121 | Report unresolved conflicts. | to-plan.md:92 | step |
| I122 | Report validation limits. | to-plan.md:92 | step |