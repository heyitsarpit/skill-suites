---
name: to-design
description: >-
  Choose or review implementation shapes through correctness, composition, and target realization.
  Use for consequential algorithms, state ownership, module boundaries, or implementation choices.
  Behavioral requirements, invariants, and test obligations belong to to-spec.
disable-model-invocation: true
metadata:
  kind: procedure
---

# To Design

Develop an implementation shape against supplied behavioral contracts and existing code.
Return a proposal or review findings. Implementation details belong in code; no design file is
required.
Use this method for an implementation choice or review; it is not a mandatory preparation phase.
Reuse adequate design and compatible duties. Required checking remains independent of authors.
A direct assignment can bind one specialist without a larger pipeline.

## 1. Ground the choice

Read the request, relevant Plan, Spec, Task, current code, and supplied findings.
Sketch realistic caller usage before choosing types and boundaries.
Use [change-impact](../change-impact/SKILL.md) for unresolved boundaries, reuse, and pivotal facts.
Distinguish required behavior from the existing mechanism. Preserve agreed guarantees.
Surface missing behavioral decisions before relying on them. Use [to-spec](../to-spec/SKILL.md)
when recording behavioral contracts is in scope.

## 2. Develop the shape

Apply only methods needed by the decision:

- [Correctness](../code-correctness/SKILL.md): representations, invariant authority, operations,
  algorithms, failure handling, publication, bounds, retries, and resource lifetimes.
- [Composition](../code-composition/SKILL.md): concerns, protocols, dependency contracts,
  meaningful boundaries, and visible ordering or fallback policy.
- [Performance design](../design-for-performance/SKILL.md): workload, cost model, and resource
  budgets when performance affects the shape.

Correctness and composition iterate until the shape agrees across boundaries.
If composition discovers another state authority or resource lifetime, revisit correctness.
Compare extending an existing owner with a new boundary. Prefer less coordination and ongoing work.
When a requirement changes the shape, reconsider it as if that requirement existed from the start.
For consequential unsettled choices, compare distinct viable shapes. Use
[arena](../arena/SKILL.md) for independent candidates or [prototype](../prototype/SKILL.md)
for empirical uncertainty when the user chooses the experiment.

For a chosen target, read only the matching realization guide:
[TypeScript](references/realization/typescript.md), [Effect](references/realization/effect.md),
or [Rust](references/realization/rust.md). Apply its technical mapping to code or the proposal.
Historical section names describe implementation concepts, not required behavioral Spec sections.
Verify APIs against installed versions. Do not choose a new runtime or dependency without scope.
The [historical worked example](references/example.md) illustrates the former combined format.
Use its algorithms, composition, and realization only when useful to the assigned design question.
It is not a required artifact template.

## 3. Challenge and return

Check the shape against the behavioral contract, alternatives, and supporting evidence.
Require named enforcement for invariants, complete boundary contracts, and relevant failure
scenarios.
Use [design-for-verification](../design-for-verification/SKILL.md) for observations and
[testing-policy](../testing-policy/SKILL.md) for executable checks.
Design judgment does not establish passing implementation evidence.
Return findings to designers; repeat affected checks within the assigned budget.

Return the chosen shape and reason, enforcement, tradeoffs, checks, and unresolved risks.
For a review, return findings and a snapshot-bound PASS, ISSUES, or BLOCKED verdict.
Record consequential rationale in the existing Task only when recording is assigned.
Report behavioral contract changes and objective conflicts; do not silently change agreed intent.
Stop at the assigned boundary. This method does not automatically start implementation.
