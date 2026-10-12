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
- Investigate discoverable facts; ask the human about consequential objective choices the
  request has not settled.
- Use [design-for-verification](../design-for-verification/SKILL.md) when outcomes need measurable
  targets or diagnostics. Scale the workflow to consequences and unresolved uncertainty.
- Treat authorization as part of scope. Selecting a procedure does not authorize external actions,
  global configuration, persistent monitoring, commits, or merges.

| Requested result                               | Route                                                |
|------------------------------------------------|------------------------------------------------------|
| Shared objective or unresolved product choices | [planning](../planning/SKILL.md)                     |
| Current behavior or historical rationale       | [how](../how/SKILL.md), [why](../why/SKILL.md)       |
| Change safety, reuse, or downstream effects    | [change-impact](../change-impact/SKILL.md)           |
| Plan recording or reconciliation               | [to-plan](../to-plan/SKILL.md)                       |
| Task decomposition and recording               | [to-task](../to-task/SKILL.md)                       |
| Technical contract proposal or revision        | [to-spec](../to-spec/SKILL.md)                       |
| Implement or repair a bounded slice            | [execute-task](../execute-task/SKILL.md)             |
| Sustained tuning against a target              | [hillclimb](../hillclimb/SKILL.md)                   |
| Parallel slices or a multi-task program        | [orchestrate](../orchestrate/SKILL.md)               |
| Compare independent candidate artifacts        | [arena](../arena/SKILL.md)                           |
| Create or audit real-behavior verification     | Use create-verification below.                       |
| Independent implementation review              | [review](../review/SKILL.md), currently draft        |
| Recurring project defects                      | [recurring defects](references/recurring-defects.md) |
| Session lessons                                | [reflect](../reflect/SKILL.md)                       |
| Turn learnings into skill guidance             | [create-skill](../create-skill/SKILL.md)             |
| Suite setup                                    | [setup-workflow](../setup-workflow/SKILL.md)         |
| Suite usage questions                          | [usage guide](references/usage.md)                   |

Writers are [to-plan](../to-plan/SKILL.md), [to-task](../to-task/SKILL.md), and
[to-spec](../to-spec/SKILL.md). Use [workflow-cli](../workflow-cli/SKILL.md) for mechanics only.
Use [create-verification](../create-verification/SKILL.md) to create a missing verifier or audit an
existing one. Load its [audit checklist](../create-verification/references/audit.md) for a requested
audit, recipe-invalidating changes, or failures indicating stale instructions. Declare the audit
scope; ordinary checks stay limited to affected behavior.
Pure diagnosis uses change-impact's investigation and relevant diagnostic principles; return
evidence without applying a repair unless requested. A defect repair enters execute-task's
root-cause loop.

For recurring defects, load the investigation reference and route agreed implementation to
execute-task; mechanism selection remains with encode-lessons-in-structure.
For usage questions, load the usage guide and answer without starting work or configuration.

## Continue and reroute

Follow the selected procedure's ownership, evidence, and handoff rules.
Reassess when findings change scope, invalidate evidence, or expose missing contracts.
Apply [keep-intent-aligned](../keep-intent-aligned/SKILL.md) only for material reconciliation;
agent proposals remain distinguishable from human decisions while authorized work continues.
Continue independent work when a human choice blocks another branch.

If no route fits, use [bounded run design](references/run-design.md) to compose existing procedures.
A cross-cutting request may need that composition; size alone does not require candidate comparison.
Link supporting project material in workflow/docs/ or existing locations. Keep decisions, contracts,
and acceptance judgments in their owning Plan, Spec, or Task.
Report the requested result, actual verification, and remaining limits.
Unavailable capabilities and procedures marked draft limit claims. Report those limits even
when a build succeeds.
