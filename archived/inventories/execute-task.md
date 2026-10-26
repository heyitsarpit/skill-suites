# Inventory: execute-task

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | The skill is named `execute-task`. | suites/workflow/execute-task/SKILL.md:2 | definition |
| I2 | Deliver one bounded workflow Task as mergeable code with acceptance evidence. | suites/workflow/execute-task/SKILL.md:4 | definition |
| I3 | Use the skill for features, behavior-preserving refactors, integration changes, and repairs. | suites/workflow/execute-task/SKILL.md:5 | rule |
| I4 | Continue checks and repairs within the authorized Task or Task set. | suites/workflow/execute-task/SKILL.md:6 | rule |
| I5 | The skill is a procedure. | suites/workflow/execute-task/SKILL.md:7 | definition |
| I6 | Deliver the authorized Task or Task set through implementation, checks, repairs, integration, and records. | suites/workflow/execute-task/SKILL.md:13 | rule |
| I7 | Use implementation guidance (`execute-task`) where needed. | suites/workflow/execute-task/SKILL.md:14 | routing |
| I8 | Use acceptance checks (`check-task`) where needed. | suites/workflow/execute-task/SKILL.md:14-15 | routing |
| I9 | Match the request to a Task and its relevant Plan/Spec commitments. | suites/workflow/execute-task/SKILL.md:19 | step |
| I10 | Read relevant Plan Verification targets before implementation. | suites/workflow/execute-task/SKILL.md:20 | step |
| I11 | Read Spec Invariants before implementation. | suites/workflow/execute-task/SKILL.md:20 | step |
| I12 | Inspect Task blockers. | suites/workflow/execute-task/SKILL.md:21 | step |
| I13 | Inspect current Git/base/dirty state. | suites/workflow/execute-task/SKILL.md:21 | step |
| I14 | Resolve required prerequisites before implementation. | suites/workflow/execute-task/SKILL.md:22 | step |
| I15 | Account for existing work before implementation. | suites/workflow/execute-task/SKILL.md:22 | step |
| I16 | A matching Task alone is not ready work. | suites/workflow/execute-task/SKILL.md:22 | qualifier |
| I17 | If no Task matches, report the missing scope. | suites/workflow/execute-task/SKILL.md:23 | exception |
| I18 | If no Task matches, never substitute unrelated ready work. | suites/workflow/execute-task/SKILL.md:23 | exception |
| I19 | Use `change-impact` for unresolved boundaries. | suites/workflow/execute-task/SKILL.md:23 | routing |
| I20 | For small impact with unchanged contracts and settled assumptions, reuse design and proceed. | suites/workflow/execute-task/SKILL.md:25 | qualifier |
| I21 | Otherwise, surface behavioral gaps before affected code. | suites/workflow/execute-task/SKILL.md:26 | qualifier |
| I22 | Do not silently change agreed guarantees. | suites/workflow/execute-task/SKILL.md:26 | rule |
| I23 | Use `to-design` for implementation-shape decisions when needed. | suites/workflow/execute-task/SKILL.md:27 | routing |
| I24 | A bounded unchanged-contract slice can assign design assessment and implementation to one author. | suites/workflow/execute-task/SKILL.md:28 | qualifier |
| I25 | Resolve objective conflicts with the user. | suites/workflow/execute-task/SKILL.md:29 | rule |
| I26 | Continue unaffected authorized work when resolving objective conflicts. | suites/workflow/execute-task/SKILL.md:29 | qualifier |
| I27 | Implement against the matching Task. | suites/workflow/execute-task/SKILL.md:33 | step |
| I28 | Implement against current contracts. | suites/workflow/execute-task/SKILL.md:33 | step |
| I29 | Implement against cause/repro findings. | suites/workflow/execute-task/SKILL.md:33 | step |
| I30 | Implement against write paths. | suites/workflow/execute-task/SKILL.md:33 | step |
| I31 | Implement against the exact base. | suites/workflow/execute-task/SKILL.md:33 | step |
| I32 | Implement against checks. | suites/workflow/execute-task/SKILL.md:33 | step |
| I33 | Apply implementation guidance (`execute-task`). | suites/workflow/execute-task/SKILL.md:34 | routing |
| I34 | Apply the installed lint reference (`setup-workflow`). | suites/workflow/execute-task/SKILL.md:34-35 | routing |
| I35 | Integrate consumers within scope. | suites/workflow/execute-task/SKILL.md:35-36 | rule |
| I36 | One writer owns each shared artifact or Git topology operation. | suites/workflow/execute-task/SKILL.md:37 | rule |
| I37 | Build and run assigned checks. | suites/workflow/execute-task/SKILL.md:38 | step |
| I38 | Exercise a narrow complete path early. | suites/workflow/execute-task/SKILL.md:38 | step |
| I39 | After two failed repairs under one premise, use `principle-fix-root-causes` before another patch. | suites/workflow/execute-task/SKILL.md:39-40 | threshold |
| I40 | Assign Task acceptance checking (`check-task`). | suites/workflow/execute-task/SKILL.md:44 | step |
| I41 | Reuse current scoped evidence when assigning Task acceptance checking. | suites/workflow/execute-task/SKILL.md:44-45 | qualifier |
| I42 | Keep required checking independent of the implementer. | suites/workflow/execute-task/SKILL.md:46 | rule |
| I43 | Repair product defects. | suites/workflow/execute-task/SKILL.md:47 | rule |
| I44 | Repair missing assigned tests. | suites/workflow/execute-task/SKILL.md:47 | rule |
| I45 | Surface contract gaps. | suites/workflow/execute-task/SKILL.md:47 | rule |
| I46 | Surface objective conflicts. | suites/workflow/execute-task/SKILL.md:47 | rule |
| I47 | Preserve acceptance when repairing findings. | suites/workflow/execute-task/SKILL.md:48 | rule |
| I48 | When a defect escapes existing checks, strengthen affected checks before reusing their evidence. | suites/workflow/execute-task/SKILL.md:49 | exception |
| I49 | Keep repairs within authorized scope. | suites/workflow/execute-task/SKILL.md:50 | rule |
| I50 | Preserve agreed guarantees during repairs. | suites/workflow/execute-task/SKILL.md:50 | rule |
| I51 | Repeat affected checks after repairs. | suites/workflow/execute-task/SKILL.md:51 | step |
| I52 | Changed patches invalidate affected verdicts. | suites/workflow/execute-task/SKILL.md:51-52 | rule |
| I53 | Changed bases invalidate affected verdicts. | suites/workflow/execute-task/SKILL.md:51-52 | rule |
| I54 | Changed dependencies invalidate affected verdicts. | suites/workflow/execute-task/SKILL.md:51-52 | rule |
| I55 | Obtain results for the final snapshot after affected verdicts are invalidated. | suites/workflow/execute-task/SKILL.md:52 | rule |
| I56 | Refresh affected Plan procedures through `to-plan` within write scope. | suites/workflow/execute-task/SKILL.md:53-54 | qualifier |
| I57 | If outside write scope, report the needed edit and location. | suites/workflow/execute-task/SKILL.md:54-55 | exception |
| I58 | Store findings in the Task's supported fields. | suites/workflow/execute-task/SKILL.md:57 | rule |
| I59 | Store the snapshot in the Task's supported fields. | suites/workflow/execute-task/SKILL.md:57 | rule |
| I60 | Store commands in the Task's supported fields. | suites/workflow/execute-task/SKILL.md:57 | rule |
| I61 | Store conditions in the Task's supported fields. | suites/workflow/execute-task/SKILL.md:57 | rule |
| I62 | Store the verdict in the Task's supported fields. | suites/workflow/execute-task/SKILL.md:57 | rule |
| I63 | Store status in the Task's supported fields. | suites/workflow/execute-task/SKILL.md:57 | rule |
| I64 | For each changed workflow artifact, run `workflow format PATH --write`. | suites/workflow/execute-task/SKILL.md:58 | step |
| I65 | Replace `PATH` with that artifact's actual path. | suites/workflow/execute-task/SKILL.md:59 | example |
| I66 | Run `workflow check`. | suites/workflow/execute-task/SKILL.md:59 | step |
| I67 | Review the diff. | suites/workflow/execute-task/SKILL.md:59 | step |
| I68 | Mark done only when all required Task gates pass. | suites/workflow/execute-task/SKILL.md:60 | qualifier |
| I69 | If the Task's acceptance still needs integration, keep completion pending until that gate passes. | suites/workflow/execute-task/SKILL.md:60-61 | exception |
| I70 | If the Task's acceptance still needs review, keep completion pending until that gate passes. | suites/workflow/execute-task/SKILL.md:60-61 | exception |
| I71 | Use `policy-records` for material commitment/evidence changes. | suites/workflow/execute-task/SKILL.md:61-63 | routing |
| I72 | Return the patch. | suites/workflow/execute-task/SKILL.md:64 | rule |
| I73 | Return the snapshot. | suites/workflow/execute-task/SKILL.md:64 | rule |
| I74 | Return checked acceptance. | suites/workflow/execute-task/SKILL.md:64 | rule |
| I75 | Return record locations. | suites/workflow/execute-task/SKILL.md:64 | rule |
| I76 | Return remaining work. | suites/workflow/execute-task/SKILL.md:64 | rule |
| I77 | Continue required review within the authorized execution scope without routine confirmation. | suites/workflow/execute-task/SKILL.md:65-66 | rule |
| I78 | Continue required repair within the authorized execution scope without routine confirmation. | suites/workflow/execute-task/SKILL.md:65-66 | rule |
| I79 | Continue required integration within the authorized execution scope without routine confirmation. | suites/workflow/execute-task/SKILL.md:65-66 | rule |
| I80 | Continue required verification within the authorized execution scope without routine confirmation. | suites/workflow/execute-task/SKILL.md:65-66 | rule |
| I81 | Stop at completion, a limit, a hold, or a genuine user decision. | suites/workflow/execute-task/SKILL.md:66 | exception |
| I82 | Return unresolved gates honestly. | suites/workflow/execute-task/SKILL.md:67 | rule |
| I83 | Publication needs its own authority. | suites/workflow/execute-task/SKILL.md:67 | qualifier |
| I84 | Merging needs its own authority. | suites/workflow/execute-task/SKILL.md:67 | qualifier |
| I85 | Deployment needs its own authority. | suites/workflow/execute-task/SKILL.md:67 | qualifier |
| I86 | The following content is verbatim content of the archived `implement-task` package. | suites/workflow/execute-task/SKILL.md:71 | definition |
| I87 | A later rewrite integrates the archived `implement-task` content. | suites/workflow/execute-task/SKILL.md:71 | qualifier |
| I88 | Before editing, check Task blockers against the assignment. | suites/workflow/execute-task/SKILL.md:75 | step |
| I89 | Before editing, check actual Git/base/dirty state against the assignment. | suites/workflow/execute-task/SKILL.md:75 | step |
| I90 | Return unresolved blockers. | suites/workflow/execute-task/SKILL.md:76 | rule |
| I91 | Return conflicting live state. | suites/workflow/execute-task/SKILL.md:76 | rule |
| I92 | Preserve unrelated work. | suites/workflow/execute-task/SKILL.md:76 | rule |
| I93 | Implement bounded slices. | suites/workflow/execute-task/SKILL.md:78 | step |
| I94 | Check acceptance before expanding a bounded slice. | suites/workflow/execute-task/SKILL.md:78 | step |
| I95 | For behavior-preserving refactors, capture a behavior baseline or reuse one. | suites/workflow/execute-task/SKILL.md:79 | qualifier |
| I96 | For behavior-preserving refactors, check each move. | suites/workflow/execute-task/SKILL.md:80 | qualifier |
| I97 | Type checks alone do not prove preserved behavior. | suites/workflow/execute-task/SKILL.md:80 | qualifier |
| I98 | For internal API replacements, inventory callers. | suites/workflow/execute-task/SKILL.md:81 | qualifier |
| I99 | For internal API replacements, migrate callers. | suites/workflow/execute-task/SKILL.md:81 | qualifier |
| I100 | For internal API replacements, remove the old path within the migration boundary. | suites/workflow/execute-task/SKILL.md:81-82 | qualifier |
| I101 | Preserve external compatibility for internal API replacements. | suites/workflow/execute-task/SKILL.md:82 | qualifier |
| I102 | Give temporary adapters a removal condition. | suites/workflow/execute-task/SKILL.md:82-83 | qualifier |
| I103 | Include cleanup in acceptance for temporary adapters. | suites/workflow/execute-task/SKILL.md:83 | qualifier |
| I104 | Declare permitted intermediate failures. | suites/workflow/execute-task/SKILL.md:83-84 | qualifier |
| I105 | Require final static checks at the boundary. | suites/workflow/execute-task/SKILL.md:84 | qualifier |
| I106 | Require final runtime checks at the boundary. | suites/workflow/execute-task/SKILL.md:84 | qualifier |
| I107 | For repairs, apply `principle-fix-root-causes`. | suites/workflow/execute-task/SKILL.md:85 | routing |
| I108 | Use `diagnose` only for unresolved causes. | suites/workflow/execute-task/SKILL.md:85 | qualifier |
| I109 | Reuse settled reproduction. | suites/workflow/execute-task/SKILL.md:85 | rule |
| I110 | Write missing assigned repeatable public-boundary tests. | suites/workflow/execute-task/SKILL.md:86 | qualifier |
| I111 | Use `policy-testing` when writing missing assigned repeatable public-boundary tests. | suites/workflow/execute-task/SKILL.md:86 | routing |
| I112 | Run the assigned checks on the final snapshot. | suites/workflow/execute-task/SKILL.md:86-87 | step |
| I113 | Return actual results. | suites/workflow/execute-task/SKILL.md:87 | rule |
| I114 | Return explicit blocked or unrun scope. | suites/workflow/execute-task/SKILL.md:87 | rule |
| I115 | A build alone does not prove behavior. | suites/workflow/execute-task/SKILL.md:87 | qualifier |
| I116 | Run the lint and formatting procedure below. | suites/workflow/execute-task/SKILL.md:89 | routing |
| I117 | Repair diagnostics within scope. | suites/workflow/execute-task/SKILL.md:89 | rule |
| I118 | Return the patch/snapshot. | suites/workflow/execute-task/SKILL.md:91 | rule |
| I119 | Return actual commands and results. | suites/workflow/execute-task/SKILL.md:91 | rule |
| I120 | Return conditions. | suites/workflow/execute-task/SKILL.md:91 | rule |
| I121 | Return defects. | suites/workflow/execute-task/SKILL.md:91 | rule |
| I122 | Return remaining blockers. | suites/workflow/execute-task/SKILL.md:91 | rule |
| I123 | Use `setup-workflow` for configured lint commands. | suites/workflow/execute-task/SKILL.md:95 | routing |
| I124 | Use `setup-workflow` for configured formatter commands. | suites/workflow/execute-task/SKILL.md:95 | routing |
| I125 | Run the formatter. | suites/workflow/execute-task/SKILL.md:98 | step |
| I126 | Apply required formatting if the formatter only checks. | suites/workflow/execute-task/SKILL.md:98 | exception |
| I127 | Inspect the diff after formatting. | suites/workflow/execute-task/SKILL.md:98 | step |
| I128 | Run lint. | suites/workflow/execute-task/SKILL.md:99 | step |
| I129 | Fix every lint error within the assigned write scope. | suites/workflow/execute-task/SKILL.md:99 | rule |
| I130 | Fix every lint warning within the assigned write scope. | suites/workflow/execute-task/SKILL.md:99 | rule |
| I131 | Rerun formatting after repairs. | suites/workflow/execute-task/SKILL.md:100 | step |
| I132 | Rerun lint after repairs. | suites/workflow/execute-task/SKILL.md:100 | step |
| I133 | Return commands, output, and snapshot identity. | suites/workflow/execute-task/SKILL.md:100 | rule |
| I134 | Pass requires successful formatting. | suites/workflow/execute-task/SKILL.md:102 | threshold |
| I135 | Pass requires zero lint errors. | suites/workflow/execute-task/SKILL.md:102 | threshold |
| I136 | Pass requires zero lint warnings. | suites/workflow/execute-task/SKILL.md:102 | threshold |
| I137 | Inspect output, not only exit status. | suites/workflow/execute-task/SKILL.md:102 | rule |
| I138 | Do not suppress diagnostics. | suites/workflow/execute-task/SKILL.md:103 | rule |
| I139 | Do not weaken rules. | suites/workflow/execute-task/SKILL.md:103 | rule |
| I140 | Return out-of-scope failures to the caller. | suites/workflow/execute-task/SKILL.md:103-104 | exception |
| I141 | Checkers assess final receipts. | suites/workflow/execute-task/SKILL.md:105 | definition |
| I142 | Rerun only read-only commands when checking final receipts. | suites/workflow/execute-task/SKILL.md:105 | qualifier |
| I143 | Return mutating checks to the implementer. | suites/workflow/execute-task/SKILL.md:105-106 | exception |