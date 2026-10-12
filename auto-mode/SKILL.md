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

Select the narrowest procedure that produces the requested result. Load its instructions by path
when native skill invocation is unavailable. Do not load the whole suite or turn every request into
planning, artifact creation, delegation, or implementation.

## Establish the route

- Read the request and supplied context. Recover missing continuation state through
  [recall](../recall/SKILL.md) only when prior work matters.
- Distinguish intended outcomes from discoverable facts. Investigate facts; ask the human for
  consequential objective choices that the request has not settled.
- Use [design-for-verification](../design-for-verification/SKILL.md) when outcomes need measurable
  targets or diagnostics. Scale the workflow to consequences and unresolved uncertainty.
- Treat authorization as part of scope. Selecting a procedure does not authorize external actions,
  global configuration, persistent monitoring, commits, or merges.

| Requested result                               | Route                                          |
|------------------------------------------------|------------------------------------------------|
| Shared objective or unresolved product choices | [planning](../planning/SKILL.md)               |
| Current behavior or historical rationale       | [how](../how/SKILL.md), [why](../why/SKILL.md) |
| Change safety, reuse, or downstream effects    | [change-impact](../change-impact/SKILL.md)     |
| Plan, Task, or technical contract recording    | Use the appropriate writer below.              |
| Implement or repair a bounded slice            | [execute-task](../execute-task/SKILL.md)       |
| Sustained tuning against a target              | [hillclimb](../hillclimb/SKILL.md)             |
| Parallel slices or a multi-task program        | [orchestrate](../orchestrate/SKILL.md)         |
| Compare independent candidate artifacts        | [arena](../arena/SKILL.md)                     |
| Create or audit real-behavior verification     | Use the verification procedures below.         |
| Independent implementation review              | [review](../review/SKILL.md), currently draft  |
| Recurring project defects                      | [correct](../correct/SKILL.md)                 |
| Session lessons                                | [reflect](../reflect/SKILL.md)                 |
| Suite setup                                    | [setup-workflow](../setup-workflow/SKILL.md)   |
| Suite usage questions                          | [workflow-help](../workflow-help/SKILL.md)     |

Writers are [to-plan](../to-plan/SKILL.md), [to-task](../to-task/SKILL.md), and
[to-spec](../to-spec/SKILL.md). Use [workflow-cli](../workflow-cli/SKILL.md) for mechanics only.
Verification procedures are [create-verification](../create-verification/SKILL.md)
and [maintain-verification](../maintain-verification/SKILL.md).
Pure diagnosis uses change-impact's investigation and relevant diagnostic principles; return
evidence
without applying a repair unless requested. A defect repair enters execute-task's root-cause loop.

## Continue and reroute

Follow the selected procedure's ownership, evidence, and handoff rules.
Reassess when findings change scope, invalidate evidence, or expose missing contracts.
Apply [keep-intent-aligned](../keep-intent-aligned/SKILL.md) only for material reconciliation;
agent proposals remain distinguishable from human decisions while authorized work continues.
Continue independent work when a human choice blocks another branch.

If no route fits, use [bounded run design](references/run-design.md) to compose existing procedures.
A cross-cutting request may need that composition; size alone does not require candidate comparison.
Report the requested result, actual verification, and remaining limits.
Unavailable capabilities and draft routes limit claims; do not conceal them with a successful build.
