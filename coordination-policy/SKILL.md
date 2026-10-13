---
name: coordination-policy
description: >-
  Separate pipeline coordination from artifact work and disclose context by assignment.
  Apply when composing workflows, delegating methods, or writing multi-role instructions.
disable-model-invocation: true
metadata:
  kind: policy
---

# Coordination policy

## Assign work

- Coordinator: dispatch, monitor, route failures, advance gates.
- Author/executor: produce artifacts. Integrator: combine outputs. Record writer: update records.
- Checker: judge artifacts and evidence; return findings. Authors repair artifacts.
  Checkers do not edit reviewed artifacts or weaken expectations.
  Keep required checking independent of authors.
- Assign each needed duty; reuse compatible roles explicitly. Coordinators do no specialist work.

## Disclose only what the role needs

- Coordinator reads the scenario playbook and composite procedures. Specialists read only their
  assigned methods and references; never hand them a coordination entrypoint.
- Brief each role with its objective, phase, inputs, decisions, rationale, scope, checks, budget,
  and return shape. Include relevant principles, dependencies, and unresolved questions.
- Setup supplies project tools, invocation, and model preferences. The selected playbook supplies
  assignments and limits. Planning/design supplies commitments and checks. Leaves retain local
  guards.

## Advance on checked evidence

- Checker inspects artifacts and evidence; returns scope, revision, conditions, verdict, gaps,
  and evidence locations.
- Coordinator checks receipt identity and currency; advances only on required passing verdicts.
- Check combined artifacts after integration. Self-checks do not satisfy required independent gates.

## Route failures

| Failure | Return to |
|---|---|
| Tool, model, delegation | Setup/coordinator |
| Product defect | Executor |
| Contract gap | Designer |
| Evidence gap | Checker/runtime operator |
| Authority or objective conflict | Conversation owner |

Leaves report broken prerequisites. Reopen only decisions invalidated by findings.

## Direct entry and small work

- Direct invocation binds a specialist role, scope, inputs, and endpoint; establish missing
  prerequisites through narrow setup. Conversational skills need no role declaration.
- Select permitted serial execution or reduced staffing upstream. Report lost independence;
  required independent gates remain blocked.
- Omit irrelevant phases; reuse valid evidence. Keep fallback policy here, not in every leaf.
