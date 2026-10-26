# Inventory: principle-fix-root-causes

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Apply when debugging crashes, regressions, restart failures, or recurring workarounds. | suites/workflow/principle-fix-root-causes/SKILL.md:4-6 | qualifier |
| I2 | Trace a reproduced symptom to its failure mechanism before choosing a repair. | suites/workflow/principle-fix-root-causes/SKILL.md:4-6 | rule |
| I3 | Verify the bounded repair rather than merely suppressing the symptom. | suites/workflow/principle-fix-root-causes/SKILL.md:4-6 | rule |
| I4 | When debugging, trace the problem to its demonstrated failure mechanism. | suites/workflow/principle-fix-root-causes/SKILL.md:13 | rule |
| I5 | For an authorized repair, fix that cause at its responsible owner or boundary. | suites/workflow/principle-fix-root-causes/SKILL.md:14 | qualifier |
| I6 | For material diagnosis findings, apply `policy-records`. | suites/workflow/principle-fix-root-causes/SKILL.md:15-16 | routing |
| I7 | Compare the cause with recorded commitments. | suites/workflow/principle-fix-root-causes/SKILL.md:15-18 | rule |
| I8 | Keep reproduction and causal evidence in the Task. | suites/workflow/principle-fix-root-causes/SKILL.md:15-18 | rule |
| I9 | Symptom fixes accumulate. | suites/workflow/principle-fix-root-causes/SKILL.md:20-21 | qualifier |
| I10 | Each workaround makes the system harder to reason about. | suites/workflow/principle-fix-root-causes/SKILL.md:20-21 | qualifier |
| I11 | A symptom workaround leaves the real bug in place. | suites/workflow/principle-fix-root-causes/SKILL.md:20-21 | qualifier |
| I12 | Root-cause fixes can cost more upfront but reduce total debugging work. | suites/workflow/principle-fix-root-causes/SKILL.md:20-21 | qualifier |
| I13 | Reproduce first. | suites/workflow/principle-fix-root-causes/SKILL.md:25 | step |
| I14 | Keep the inputs, conditions, and observed failure. | suites/workflow/principle-fix-root-causes/SKILL.md:25 | rule |
| I15 | Ask “why” until the evidence connects the symptom to the failing owner, transition, or boundary. | suites/workflow/principle-fix-root-causes/SKILL.md:26 | step |
| I16 | Distinguish an observed mechanism from a hypothesis. | suites/workflow/principle-fix-root-causes/SKILL.md:27 | rule |
| I17 | A plausible story is not confirmation. | suites/workflow/principle-fix-root-causes/SKILL.md:27 | qualifier |
| I18 | Do not add guards merely to silence a crash. | suites/workflow/principle-fix-root-causes/SKILL.md:28 | exception |
| I19 | Validation that enforces a real boundary or invariant may be the correct repair. | suites/workflow/principle-fix-root-causes/SKILL.md:28-29 | exception |
| I20 | Prove why validation belongs at that boundary or invariant. | suites/workflow/principle-fix-root-causes/SKILL.md:28-29 | rule |
| I21 | A long workaround explanation is a signal to investigate. | suites/workflow/principle-fix-root-causes/SKILL.md:30-31 | qualifier |
| I22 | A long workaround explanation is not proof that the code or comment is wrong. | suites/workflow/principle-fix-root-causes/SKILL.md:30-31 | qualifier |
| I23 | Preserve documented compatibility and operational constraints. | suites/workflow/principle-fix-root-causes/SKILL.md:30-31 | rule |
| I24 | Check for the pattern, not just the instance. | suites/workflow/principle-fix-root-causes/SKILL.md:32-33 | rule |
| I25 | Search related paths. | suites/workflow/principle-fix-root-causes/SKILL.md:32-33 | step |
| I26 | Repair within agreed scope. | suites/workflow/principle-fix-root-causes/SKILL.md:32-33 | qualifier |
| I27 | Return wider instances as evidenced work rather than silently expanding the task. | suites/workflow/principle-fix-root-causes/SKILL.md:32-33 | rule |
| I28 | When stuck, instrument. | suites/workflow/principle-fix-root-causes/SKILL.md:34 | qualifier |
| I29 | Read the actual error and observe the relevant state. | suites/workflow/principle-fix-root-causes/SKILL.md:34 | step |
| I30 | Do not guess. | suites/workflow/principle-fix-root-causes/SKILL.md:34 | rule |
| I31 | When something fails after restart, inspect persistent state. | suites/workflow/principle-fix-root-causes/SKILL.md:38-40 | qualifier |
| I32 | Configuration, caches, lock files, and serialized values are examples of persistent state to inspect. | suites/workflow/principle-fix-root-causes/SKILL.md:38-40 | example |
| I33 | If resetting an isolated copy restores behavior, prioritize state validation as a hypothesis. | suites/workflow/principle-fix-root-causes/SKILL.md:39-40 | qualifier |
| I34 | Do not delete the user’s state. | suites/workflow/principle-fix-root-causes/SKILL.md:40 | exception |
| I35 | Do not treat a reset alone as proof of the cause. | suites/workflow/principle-fix-root-causes/SKILL.md:40 | qualifier |
| I36 | Use `policy-testing` for regression evidence. | suites/workflow/principle-fix-root-causes/SKILL.md:44 | routing |
| I37 | Report the reproduction, demonstrated cause, affected guarantee, and proposed repair. | suites/workflow/principle-fix-root-causes/SKILL.md:45 | rule |
| I38 | For a missing guarantee, propose the property that prevents the relevant failure family. | suites/workflow/principle-fix-root-causes/SKILL.md:46-47 | qualifier |
| I39 | For a missing guarantee, propose who would enforce the property. | suites/workflow/principle-fix-root-causes/SKILL.md:46-47 | qualifier |
| I40 | Proposing a property does not establish an agreed contract. | suites/workflow/principle-fix-root-causes/SKILL.md:46-47 | qualifier |
| I41 | Preserve the causal evidence and limits even when the repair needs no Spec change. | suites/workflow/principle-fix-root-causes/SKILL.md:48 | exception |
| I42 | The archived `attack-the-premise` package’s content is verbatim here. | suites/workflow/principle-fix-root-causes/SKILL.md:50-52 | definition |
| I43 | A later rewrite integrates the archived `attack-the-premise` content. | suites/workflow/principle-fix-root-causes/SKILL.md:52 | qualifier |
| I44 | When two or more fixes sharing one premise fail the same gate, suspect the premise, not just the fixes. | suites/workflow/principle-fix-root-causes/SKILL.md:56-57 | threshold |
| I45 | Each failure under a shared premise is evidence about that premise. | suites/workflow/principle-fix-root-causes/SKILL.md:56-57 | qualifier |
| I46 | When the challenged premise affects recorded intent, apply `policy-records`. | suites/workflow/principle-fix-root-causes/SKILL.md:58-60 | routing |
| I47 | When the challenged premise affects recorded intent, identify its Plan decision, Spec guarantee, or Task approach. | suites/workflow/principle-fix-root-causes/SKILL.md:58-60 | qualifier |
| I48 | Retain the failed attempts and discriminating evidence in the Task while considering a proposed reversal. | suites/workflow/principle-fix-root-causes/SKILL.md:58-60 | qualifier |
| I49 | An unrecorded hypothesis is not an agreed commitment. | suites/workflow/principle-fix-root-causes/SKILL.md:60 | definition |
| I50 | State the one sentence every failed fix assumed. | suites/workflow/principle-fix-root-causes/SKILL.md:64-65 | step |
| I51 | State the gate that still fails. | suites/workflow/principle-fix-root-causes/SKILL.md:64-65 | step |
| I52 | Keep the attempts and their evidence available. | suites/workflow/principle-fix-root-causes/SKILL.md:64-65 | rule |
| I53 | Before the next fix, take a census for an imbalance. | suites/workflow/principle-fix-root-causes/SKILL.md:66-69 | qualifier |
| I54 | For an imbalance, count it per actor across comparable runs. | suites/workflow/principle-fix-root-causes/SKILL.md:66-69 | step |
| I55 | The census shows which actors hold the imbalance, not merely its total size. | suites/workflow/principle-fix-root-causes/SKILL.md:67-68 | qualifier |
| I56 | Make the census rerunnable in accordance with `principle-make-work-rerunnable`. | suites/workflow/principle-fix-root-causes/SKILL.md:68-69 | routing |
| I57 | For another failure shape, choose an observation whose result distinguishes the competing causes. | suites/workflow/principle-fix-root-causes/SKILL.md:69 | qualifier |
| I58 | If the same few actors hold most of the imbalance on every run, inspect what assigns them that role. | suites/workflow/principle-fix-root-causes/SKILL.md:70-72 | qualifier |
| I59 | Confirm the assignment mechanism before calling it the cause. | suites/workflow/principle-fix-root-causes/SKILL.md:71-72 | qualifier |
| I60 | Follow `principle-fix-root-causes` when confirming the assignment mechanism. | suites/workflow/principle-fix-root-causes/SKILL.md:71-72 | routing |
| I61 | When the role assignment is confirmed as the cause, remove the asymmetry instead of compensating for it. | suites/workflow/principle-fix-root-causes/SKILL.md:73-76 | qualifier |
| I62 | Rotating, randomizing, or moving the role may address the asymmetry. | suites/workflow/principle-fix-root-causes/SKILL.md:73-76 | example |
| I63 | A shared pool, batched hand-off, or periodic rebalance may leave the assignment intact and add work on every run. | suites/workflow/principle-fix-root-causes/SKILL.md:74-76 | example |
| I64 | Preserve required ordering, fairness, and ownership. | suites/workflow/principle-fix-root-causes/SKILL.md:76 | rule |
| I65 | A proposed alternative still needs proof. | suites/workflow/principle-fix-root-causes/SKILL.md:76 | qualifier |
| I66 | Do not start another fix under the same premise before writing it down. | suites/workflow/principle-fix-root-causes/SKILL.md:80-81 | exception |
| I67 | Do not start another fix under the same premise before obtaining the discriminating observation. | suites/workflow/principle-fix-root-causes/SKILL.md:80-81 | exception |
| I68 | If observation is blocked, report what is needed. | suites/workflow/principle-fix-root-causes/SKILL.md:80-81 | qualifier |
| I69 | An even census does not support the persistent-skew hypothesis. | suites/workflow/principle-fix-root-causes/SKILL.md:82-83 | qualifier |
| I70 | After an even census, look elsewhere and retain the census as evidence. | suites/workflow/principle-fix-root-causes/SKILL.md:82-83 | step |
| I71 | An even census does not prove every assumption correct. | suites/workflow/principle-fix-root-causes/SKILL.md:82-83 | qualifier |
| I72 | Keep the next experiment bounded in scope and resources. | suites/workflow/principle-fix-root-causes/SKILL.md:84-86 | rule |
| I73 | If evidence changes the objective or an agreed constraint, return that decision to the human. | suites/workflow/principle-fix-root-causes/SKILL.md:84-86 | qualifier |
| I74 | Do not silently relax the gate. | suites/workflow/principle-fix-root-causes/SKILL.md:84-86 | rule |
| I75 | This principle questions a fact the current design assumes. | suites/workflow/principle-fix-root-causes/SKILL.md:88-90 | definition |
| I76 | Questioning a premise does not require rebuilding the whole design. | suites/workflow/principle-fix-root-causes/SKILL.md:88-90 | exception |
| I77 | State the premise’s source, failed attempts, discriminating observation, and proposed implication. | suites/workflow/principle-fix-root-causes/SKILL.md:89-90 | rule |
| I78 | Failure alone does not authorize a reversal. | suites/workflow/principle-fix-root-causes/SKILL.md:90 | qualifier |