# Inventory: playbook-specify

| ID | Obligation | Source | Type |
|---|---|---|---|
| I1 | Establish a correctness contract. | archived/workflow/playbooks-v1/module-design.md:3 | step |
| I2 | Explore implementation to test feasibility. | archived/workflow/playbooks-v1/module-design.md:3 | step |
| I3 | Explore implementation to expose decisions. | archived/workflow/playbooks-v1/module-design.md:3 | step |
| I4 | Use this when designing a module: Requirements and implementation planning are both requested. | archived/workflow/playbooks-v1/module-design.md:4 | qualifier |
| I5 | Reuse settled contracts or adequate design. | archived/workflow/playbooks-v1/module-design.md:5 | rule |
| I6 | Do not require both to be rewritten. | archived/workflow/playbooks-v1/module-design.md:5 | rule |
| I7 | Use the `coordination-policy` skill when assigning workers and independent checks. | archived/workflow/playbooks-v1/module-design.md:6 | routing |
| I8 | Prioritize exhaustive Invariant discovery to eliminate entire families of bugs. | archived/workflow/playbooks-v1/module-design.md:7 | rule |
| I9 | Independent review must actively try to demonstrate incompleteness. | archived/workflow/playbooks-v1/module-design.md:8 | rule |
| I10 | Use the `change-impact` skill to establish current callers. | archived/workflow/playbooks-v1/module-design.md:10 | step |
| I11 | Use the `change-impact` skill to establish contracts. | archived/workflow/playbooks-v1/module-design.md:10 | step |
| I12 | Use the `change-impact` skill to establish reusable code. | archived/workflow/playbooks-v1/module-design.md:10 | step |
| I13 | Use the `change-impact` skill to establish affected owners. | archived/workflow/playbooks-v1/module-design.md:10 | step |
| I14 | Use the `change-impact` skill to establish compatibility constraints. | archived/workflow/playbooks-v1/module-design.md:10 | step |
| I15 | Reuse current findings. | archived/workflow/playbooks-v1/module-design.md:11 | rule |
| I16 | Use the `to-spec` skill to record Requirements from agreed intent. | archived/workflow/playbooks-v1/module-design.md:12 | step |
| I17 | Use the `to-spec` skill to record Invariants from agreed intent. | archived/workflow/playbooks-v1/module-design.md:12 | step |
| I18 | Use the `to-spec` skill to record test obligations from agreed intent. | archived/workflow/playbooks-v1/module-design.md:12 | step |
| I19 | Keep unresolved choices explicit. | archived/workflow/playbooks-v1/module-design.md:13 | rule |
| I20 | Establish enough behavior to guide design. | archived/workflow/playbooks-v1/module-design.md:13 | step |
| I21 | Do not invent implementation choices to complete the contract. | archived/workflow/playbooks-v1/module-design.md:14 | rule |
| I22 | Use the `to-design` skill against that Spec snapshot. | archived/workflow/playbooks-v1/module-design.md:15 | step |
| I23 | Explore representations to challenge the contract. | archived/workflow/playbooks-v1/module-design.md:16 | step |
| I24 | Explore algorithms to challenge the contract. | archived/workflow/playbooks-v1/module-design.md:16 | step |
| I25 | Explore enforcement to challenge the contract. | archived/workflow/playbooks-v1/module-design.md:16 | step |
| I26 | Record consequential design notes only when useful. | archived/workflow/playbooks-v1/module-design.md:17 | qualifier |
| I27 | Distinguish proposals from binding obligations. | archived/workflow/playbooks-v1/module-design.md:17 | rule |
| I28 | A complete Spec does not require implementation code. | archived/workflow/playbooks-v1/module-design.md:18 | exception |
| I29 | A complete Spec does not require internal representations. | archived/workflow/playbooks-v1/module-design.md:18 | exception |
| I30 | Define where each Invariant holds: public boundary, internal state transition, or loop head. | archived/workflow/playbooks-v1/module-design.md:19 | step |
| I31 | Both methods own Invariant creation within their scope. | archived/workflow/playbooks-v1/module-design.md:20 | rule |
| I32 | Preserve unique IDs. | archived/workflow/playbooks-v1/module-design.md:20 | rule |
| I33 | Preserve clear provenance. | archived/workflow/playbooks-v1/module-design.md:20 | rule |
| I34 | Keep one active writer per file. | archived/workflow/playbooks-v1/module-design.md:21 | rule |
| I35 | Return ambiguous guarantees to `to-spec`. | archived/workflow/playbooks-v1/module-design.md:22 | step |
| I36 | Return impossible guarantees to `to-spec`. | archived/workflow/playbooks-v1/module-design.md:22 | step |
| I37 | Return changed guarantees to `to-spec`. | archived/workflow/playbooks-v1/module-design.md:22 | step |
| I38 | Preserve agreed intent. | archived/workflow/playbooks-v1/module-design.md:23 | rule |
| I39 | Preserve approval gates. | archived/workflow/playbooks-v1/module-design.md:23 | rule |
| I40 | Revisit affected design after contract changes. | archived/workflow/playbooks-v1/module-design.md:23 | step |
| I41 | Repeat until behavior and implementation agree or an unresolved decision blocks the work. | archived/workflow/playbooks-v1/module-design.md:24 | qualifier |
| I42 | Use the `check-spec` skill for the behavioral contract. | archived/workflow/playbooks-v1/module-design.md:25 | step |
| I43 | Use the `check-spec` skill for included design. | archived/workflow/playbooks-v1/module-design.md:25 | step |
| I44 | Use the `check-spec` skill for verification coverage. | archived/workflow/playbooks-v1/module-design.md:26 | step |
| I45 | Keep required reviewers independent of authors. | archived/workflow/playbooks-v1/module-design.md:26 | rule |
| I46 | Return findings to the owning method. | archived/workflow/playbooks-v1/module-design.md:27 | step |
| I47 | Recheck affected sections after repair. | archived/workflow/playbooks-v1/module-design.md:27 | step |
| I48 | Format changed Specs. | archived/workflow/playbooks-v1/module-design.md:28 | step |
| I49 | Run `workflow check`. | archived/workflow/playbooks-v1/module-design.md:28 | step |
| I50 | Inspect the diff. | archived/workflow/playbooks-v1/module-design.md:28 | step |
| I51 | Return paths. | archived/workflow/playbooks-v1/module-design.md:29 | step |
| I52 | Return the snapshot. | archived/workflow/playbooks-v1/module-design.md:29 | step |
| I53 | Return behavioral verdicts. | archived/workflow/playbooks-v1/module-design.md:29 | step |
| I54 | Return design verdicts. | archived/workflow/playbooks-v1/module-design.md:29 | step |
| I55 | Return checks. | archived/workflow/playbooks-v1/module-design.md:29 | step |
| I56 | Return unresolved obligations. | archived/workflow/playbooks-v1/module-design.md:29 | step |
| I57 | Refine affected Tasks when assigned. | archived/workflow/playbooks-v1/module-design.md:30 | qualifier |
| I58 | Stop before implementation unless execution is authorized. | archived/workflow/playbooks-v1/module-design.md:30 | exception |
| I59 | Return preparation results to the user unless an explicit combined grant covers the next phase. | archived/workflow/playbooks-v1/module-design.md:32 | exception |
| I60 | A valid Spec does not establish passing product evidence. | archived/workflow/playbooks-v1/module-design.md:33 | qualifier |
| I61 | A passing design review does not establish passing product evidence. | archived/workflow/playbooks-v1/module-design.md:33 | qualifier |