# Inventory: eval

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Evaluate skill or prompt changes through realistic blinded agent trials and observable outcomes. | suites/workflow/eval/SKILL.md:4 | definition |
| I2 | Use before promoting a variant or comparing agent behavior. | suites/workflow/eval/SKILL.md:5 | qualifier |
| I3 | Arena produces synthesized artifacts. | suites/workflow/eval/SKILL.md:5 | definition |
| I4 | Eval returns evidence and a recommendation about the guidance under test. | suites/workflow/eval/SKILL.md:6 | definition |
| I5 | Run blinded trials with bounded prompts. | suites/workflow/eval/SKILL.md:13 | step |
| I6 | Use separate judging and checking methods below. | suites/workflow/eval/SKILL.md:13 | step |
| I7 | Return a recommendation. | suites/workflow/eval/SKILL.md:14 | rule |
| I8 | Do not automatically promote guidance. | suites/workflow/eval/SKILL.md:14 | rule |
| I9 | The Designer uses the agreed target and run limits. | suites/workflow/eval/SKILL.md:20 | rule |
| I10 | Define variants. | suites/workflow/eval/SKILL.md:20 | step |
| I11 | Define realistic tasks. | suites/workflow/eval/SKILL.md:20 | step |
| I12 | Define counts. | suites/workflow/eval/SKILL.md:20 | step |
| I13 | Define models. | suites/workflow/eval/SKILL.md:20 | step |
| I14 | Define conditions. | suites/workflow/eval/SKILL.md:20 | step |
| I15 | Define 3–6 gradeable criteria. | suites/workflow/eval/SKILL.md:20-21 | threshold |
| I16 | Define executable outcome checks. | suites/workflow/eval/SKILL.md:21 | step |
| I17 | Apply `principle-design-for-verification`. | suites/workflow/eval/SKILL.md:21 | routing |
| I18 | Record revisions. | suites/workflow/eval/SKILL.md:21 | step |
| I19 | Record run identities. | suites/workflow/eval/SKILL.md:21 | step |
| I20 | Keep binding requirements in ordinary task prompts. | suites/workflow/eval/SKILL.md:22 | rule |
| I21 | Keep answer keys private. | suites/workflow/eval/SKILL.md:22 | rule |
| I22 | Keep scoring criteria private. | suites/workflow/eval/SKILL.md:22 | rule |
| I23 | Return the run design. | suites/workflow/eval/SKILL.md:23 | step |
| I24 | Return the private rubric. | suites/workflow/eval/SKILL.md:23 | step |
| I25 | Return the prompts. | suites/workflow/eval/SKILL.md:23 | step |
| I26 | Return the revisions. | suites/workflow/eval/SKILL.md:23 | step |
| I27 | Return the remaining prerequisites. | suites/workflow/eval/SKILL.md:23 | step |
| I28 | The setup/isolation owner confirms actual access boundaries. | suites/workflow/eval/SKILL.md:27 | rule |
| I29 | Separate folders alone are not security isolation. | suites/workflow/eval/SKILL.md:28 | qualifier |
| I30 | Return unavailable privacy as an explicit blinding limit before trials. | suites/workflow/eval/SKILL.md:28 | exception |
| I31 | Candidates receive ordinary project names. | suites/workflow/eval/SKILL.md:29 | rule |
| I32 | Candidates receive raw task/context. | suites/workflow/eval/SKILL.md:29 | rule |
| I33 | Candidates receive permitted actions. | suites/workflow/eval/SKILL.md:29 | rule |
| I34 | Candidates receive stop boundaries. | suites/workflow/eval/SKILL.md:29 | rule |
| I35 | Exclude variant labels from candidate materials. | suites/workflow/eval/SKILL.md:30 | rule |
| I36 | Exclude other candidates from candidate materials. | suites/workflow/eval/SKILL.md:30 | rule |
| I37 | Exclude suspected defects from candidate materials. | suites/workflow/eval/SKILL.md:30 | rule |
| I38 | Exclude scoring keys from candidate materials. | suites/workflow/eval/SKILL.md:30 | rule |
| I39 | Exclude evaluation framing from candidate materials. | suites/workflow/eval/SKILL.md:30 | rule |
| I40 | Dispatch only the declared trials. | suites/workflow/eval/SKILL.md:34 | rule |
| I41 | Dispatch within the agreed run limits. | suites/workflow/eval/SKILL.md:34 | qualifier |
| I42 | Trial operators retain artifacts. | suites/workflow/eval/SKILL.md:35 | rule |
| I43 | Trial operators retain actual checks. | suites/workflow/eval/SKILL.md:35 | rule |
| I44 | Trial operators retain scoped activity. | suites/workflow/eval/SKILL.md:35 | rule |
| I45 | Trial operators retain failures. | suites/workflow/eval/SKILL.md:35 | rule |
| I46 | Trial operators retain conditions. | suites/workflow/eval/SKILL.md:35 | rule |
| I47 | Keep failed runs. | suites/workflow/eval/SKILL.md:36 | rule |
| I48 | Keep blocked runs. | suites/workflow/eval/SKILL.md:36 | rule |
| I49 | Keep missing runs. | suites/workflow/eval/SKILL.md:36 | rule |
| I50 | Instruction-following claims need actual activity evidence. | suites/workflow/eval/SKILL.md:36 | qualifier |
| I51 | Do not infer reads from self-report. | suites/workflow/eval/SKILL.md:37 | rule |
| I52 | Do not search unrelated chats. | suites/workflow/eval/SKILL.md:37 | rule |
| I53 | Assign independent judging. | suites/workflow/eval/SKILL.md:41 | step |
| I54 | Assign independent outcome checking. | suites/workflow/eval/SKILL.md:41 | step |
| I55 | Reuse one independent worker when adequate. | suites/workflow/eval/SKILL.md:41 | exception |
| I56 | Supply neutral labels. | suites/workflow/eval/SKILL.md:42 | step |
| I57 | Supply the private rubric. | suites/workflow/eval/SKILL.md:42 | step |
| I58 | Withhold model identity without removing evidence. | suites/workflow/eval/SKILL.md:42 | rule |
| I59 | Withhold variant identity without removing evidence. | suites/workflow/eval/SKILL.md:42 | rule |
| I60 | Use configured model diversity when available. | suites/workflow/eval/SKILL.md:43 | qualifier |
| I61 | Disclose limits. | suites/workflow/eval/SKILL.md:43 | rule |
| I62 | The Judge remains independent of trial authors. | suites/workflow/eval/SKILL.md:47 | rule |
| I63 | The Judge scores supplied outputs against each private rubric criterion. | suites/workflow/eval/SKILL.md:47-48 | step |
| I64 | The Judge does not edit outputs. | suites/workflow/eval/SKILL.md:49 | rule |
| I65 | The Judge does not edit expectations. | suites/workflow/eval/SKILL.md:49 | rule |
| I66 | The Judge returns criterion scores. | suites/workflow/eval/SKILL.md:50 | step |
| I67 | The Judge returns evidence. | suites/workflow/eval/SKILL.md:50 | step |
| I68 | The Judge returns unresolved claims. | suites/workflow/eval/SKILL.md:50 | step |
| I69 | The Checker remains independent of trial authors. | suites/workflow/eval/SKILL.md:54 | rule |
| I70 | The Checker does not edit outputs. | suites/workflow/eval/SKILL.md:54 | rule |
| I71 | The Checker does not edit expectations. | suites/workflow/eval/SKILL.md:54 | rule |
| I72 | The Checker uses owned temporary outputs for checks. | suites/workflow/eval/SKILL.md:55 | rule |
| I73 | The Checker reads every output end to end. | suites/workflow/eval/SKILL.md:55 | step |
| I74 | The Checker reruns supplied checks. | suites/workflow/eval/SKILL.md:55 | step |
| I75 | The Checker inspects decisive activity. | suites/workflow/eval/SKILL.md:55-56 | step |
| I76 | Resolve disagreements against artifacts with the Judge. | suites/workflow/eval/SKILL.md:56 | step |
| I77 | Distinguish product quality from following the intended method. | suites/workflow/eval/SKILL.md:56-57 | rule |
| I78 | Assess claimed differences through `principle-explain-measurements`. | suites/workflow/eval/SKILL.md:58 | routing |
| I79 | The Checker returns claim verdicts. | suites/workflow/eval/SKILL.md:58-59 | step |
| I80 | The Checker returns run identities. | suites/workflow/eval/SKILL.md:59 | step |
| I81 | The Checker returns conditions. | suites/workflow/eval/SKILL.md:59 | step |
| I82 | The Checker returns decisive evidence. | suites/workflow/eval/SKILL.md:59 | step |
| I83 | The Checker returns missing checks. | suites/workflow/eval/SKILL.md:59 | step |
| I84 | The Analyst reads the run design. | suites/workflow/eval/SKILL.md:65 | step |
| I85 | The Analyst reads all verdicts. | suites/workflow/eval/SKILL.md:65 | step |
| I86 | The Analyst reads evidence. | suites/workflow/eval/SKILL.md:65 | step |
| I87 | Return adopt, revise, retain, or inconclusive. | suites/workflow/eval/SKILL.md:65-66 | step |
| I88 | The Analyst returns variants. | suites/workflow/eval/SKILL.md:66 | step |
| I89 | The Analyst returns criteria. | suites/workflow/eval/SKILL.md:66 | step |
| I90 | The Analyst returns counts. | suites/workflow/eval/SKILL.md:66 | step |
| I91 | The Analyst returns conditions. | suites/workflow/eval/SKILL.md:66 | step |
| I92 | The Analyst returns failures. | suites/workflow/eval/SKILL.md:66 | step |
| I93 | The Analyst returns evidence. | suites/workflow/eval/SKILL.md:66 | step |
| I94 | The Analyst returns limits. | suites/workflow/eval/SKILL.md:66 | step |
| I95 | One successful case proves only that case. | suites/workflow/eval/SKILL.md:67 | qualifier |
| I96 | Recommend the next action without promoting guidance automatically. | suites/workflow/eval/SKILL.md:71 | rule |
| I97 | Apply `policy-records` for authorized record updates. | suites/workflow/eval/SKILL.md:71 | routing |
| I98 | Preserve evidence before cleaning up owned resources. | suites/workflow/eval/SKILL.md:72 | rule |
| I99 | Create no competing experiment ledger. | suites/workflow/eval/SKILL.md:72 | rule |