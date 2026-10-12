---
name: auto-mode
description: >-
  Route software-engineering work through this workflow suite according to the requested outcome
  and current project state. Use for implementation, diagnosis, planning, verification, or
  coordination requests; direct questions stay bounded and casual conversation needs no workflow.
metadata:
  kind: procedure
---

# Auto mode

Match the request to a procedure. Read its steps, run them, and verify the real result. Load files
by path when native skill invocation is unavailable. Casual conversation needs no workflow.

## 1. Match the request

- Read the request and supplied context. Recover missing continuation state through
  [recall](../recall/SKILL.md) only when prior work matters.
- Investigate discoverable facts; ask the human about consequential objective choices the request
  has not settled.
- Use [design-for-verification](../design-for-verification/SKILL.md) when outcomes need measurable
  targets or diagnostics. Scale the workflow to consequences and unresolved uncertainty.
- Treat authorization as part of scope. Selecting a procedure does not authorize external actions,
  global configuration, persistent monitoring, commits, or merges.

For a large migration or cross-cutting change that needs coordinated phases, use
[bounded run design](references/run-design.md), even when a narrower procedure owns each slice.
Reuse an existing phase outline instead of replanning settled work. Use the same reference when no
route fits. A standing multi-task program belongs to orchestrate; candidate comparison stays
conditional.

| Requested result                               | Route                                                         |
|------------------------------------------------|---------------------------------------------------------------|
| Shared objective or unresolved product choices | [planning](../planning/SKILL.md)                              |
| Current behavior or historical rationale       | [how](../how/SKILL.md), [why](../why/SKILL.md)                |
| Change safety, reuse, or downstream effects    | [change-impact](../change-impact/SKILL.md)                    |
| Plan recording or reconciliation               | [to-plan](../to-plan/SKILL.md)                                |
| Task decomposition and recording               | [to-task](../to-task/SKILL.md)                                |
| Technical contract proposal or revision        | [to-spec](../to-spec/SKILL.md)                                |
| Explain a failure or establish its cause       | [diagnose](../diagnose/SKILL.md)                              |
| Implement or repair a bounded slice            | [execute-task](../execute-task/SKILL.md)                      |
| Behavior-preserving refactoring                | [execute-task](../execute-task/SKILL.md)                      |
| Performance review or bounded optimization     | [optimize-software](../optimize-software/SKILL.md)            |
| Sustained tuning against a target              | [hillclimb](../hillclimb/SKILL.md)                            |
| Parallel slices or a multi-task program        | [orchestrate](../orchestrate/SKILL.md)                        |
| Test a skill or prompt variant's behavior      | [eval](../eval/SKILL.md)                                      |
| Settle a choice through a throwaway artifact   | [prototype](../prototype/SKILL.md)                            |
| Pause or hand off an active run                | [orchestrate pause](../orchestrate/references/pause.md)       |
| Brief the user on the current chat             | [recall briefing](../recall/references/current-chat-brief.md) |
| Compare independent candidate artifacts        | [arena](../arena/SKILL.md)                                    |
| Runtime checks and recipe audits               | [Runtime verification](../runtime-verification/SKILL.md)      |
| Independent implementation review              | [review](../review/SKILL.md), currently draft                 |
| Recurring project defects                      | [recurring defects](references/recurring-defects.md)          |
| Session lessons                                | [reflect](../reflect/SKILL.md)                                |
| Turn learnings into skill guidance             | [create-skill](../create-skill/SKILL.md)                      |
| Suite setup                                    | [setup-workflow](../setup-workflow/SKILL.md)                  |
| Suite usage questions                          | [usage guide](references/usage.md)                            |

Writers are [to-plan](../to-plan/SKILL.md), [to-task](../to-task/SKILL.md), and
[to-spec](../to-spec/SKILL.md). Use [workflow-cli](../workflow-cli/SKILL.md) for mechanics only.
Use [diagnose](../diagnose/SKILL.md) for failure investigation.
It returns causal evidence; a requested repair enters execute-task's root-cause loop.

For recurring defects, load the investigation reference and route agreed implementation to
execute-task; mechanism selection remains with encode-lessons-in-structure. For usage questions,
load the usage guide and answer without starting work or configuration.

## 2. Run the selected procedure

Read the procedure and relevant linked principles before using them. Follow its steps and handoffs.
Use an existing harness checklist when available; durable progress belongs in the owning Task.
Mark an intentionally skipped step with its reason. Choose
models from configured assignments. Give each worker a standalone scope and accessible sources.
Inspect the worker's artifact and evidence yourself; you own the result.

## 3. Verify, reconcile, and reply

Reassess when findings change scope, invalidate evidence, or expose missing contracts. Apply
[keep-intent-aligned](../keep-intent-aligned/SKILL.md) only for material reconciliation; agent
proposals remain distinguishable from human decisions while authorized work continues. Continue
independent work when a human choice blocks another branch.

Link supporting project material in workflow/reference/ or existing locations. Keep decisions,
contracts,
and acceptance judgments in their owning Plan, Spec, or Task. Verify the requested behavior or
artifact on its real surface. Report the result, evidence, material choices, and remaining limits. A
successful build alone does not prove the outcome. Unavailable capabilities and procedures marked
draft limit claims. Report those limits even when a build succeeds.
