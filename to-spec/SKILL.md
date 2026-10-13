---
name: to-spec
description: >-
  Coordinate phase agents to develop and record technical contracts through Change Impact,
  Correctness, Composition, and Verify. Use to propose, update, or supersede a Spec from a request
  or implementation, diagnosis, and review findings, grounded in agreed intent.
disable-model-invocation: true
metadata:
  kind: procedure
---

# To Spec

Coordinate a consequential contract design. Use the supplied scope, commitments, graph, tool
invocation, and project root. Apply [coordination-policy](../coordination-policy/SKILL.md).
Reuse settled design and valid evidence. A bounded direct revision can use one assigned author;
required independent review still needs another actor.

## 1. Assign needed roles

| Role | Assignment |
|---|---|
| Spec author | Sourced intake, shared document edits, combined phase findings |
| Impact investigator | Boundaries, reuse, risks, pivotal facts |
| Correctness designer | Model, invariant authority, operations, lifetimes |
| Composition designer | Flows, protocols, dependencies, contract closure |
| Verification designer | Observable checks, attacks, diagnostics, coverage |
| Spec checker | Completeness and current design verdict |

The calling coordinator routes these assignments; it does not author or check the Spec.
Reuse compatible specialist/author duties explicitly. Give each assignment its relevant inputs,
method, write scope, and return boundary. One Spec author controls shared writes.

## 2. Develop and reconcile

The Spec author reads [author guidance](references/spec-author.md). Sketch realistic caller usage
before choosing types and boundaries. Investigators use [change-impact](../change-impact/SKILL.md);
designers use [code-correctness](../code-correctness/SKILL.md) and
[code-composition](../code-composition/SKILL.md). Verification design uses
[design-for-verification](../design-for-verification/SKILL.md).
For unresolved consequential choices, compare at least two distinct viable shapes. Use
[arena](../arena/SKILL.md) when independent candidates help or
[prototype](../prototype/SKILL.md) for empirical uncertainty.

When a requirement changes ownership, states, or contracts, designers reconsider the shape as if
it existed from the start. Compare extending the existing owner with another boundary; prefer
less coordination and ongoing complexity. Reconsider recurring workarounds too.
Preserve agreed guarantees; deliver the chosen shape incrementally.

Correctness and Composition iterate until contracts agree. Realization stays with those designers
when a target is chosen; read only its matching realization guide. Reuse gaps return to Impact.
Specialists return proposed fields, reasons, evidence, and open issues. The Spec author combines
findings and publishes the updated snapshot to affected roles. Failed prerequisites block consumers.
Changed project decisions go to the conversation/Plan owner through
[keep-intent-aligned](../keep-intent-aligned/SKILL.md).

## 3. Check and hand off

Assign [Spec checking](references/spec-checker.md) on the finalized snapshot. Route issues to their
named author/designer. Recheck affected gates after edits. Required unresolved review remains open.
The coordinator advances on a current passing verdict, not its own completeness judgment.
The assigned Task writer records implementation/verification work through
[to-task](../to-task/SKILL.md).
Return Spec locations, snapshot, provenance, current verdict, unresolved obligations, and next work.

## Goal

Minimize new code through coherent architecture. Fewer lines never justify weaker correctness.
The full field/format method and example remain with the Spec author; coordinators do not load them
merely to dispatch a phase.
