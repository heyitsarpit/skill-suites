---
name: playbook-specify
description: >-
  Write module Specs for planned work: ground in current code, record Requirements, Invariants,
  and test obligations, explore implementation shape to test feasibility, reconcile the two, and
  get an independent Spec check. Stops before code. Use after a Plan and Tasks exist, or to design
  a module when both its requirements and its implementation shape are wanted.
metadata:
  kind: playbook
  uses: [change-impact, to-spec, to-design, performance, prototype, check-spec, to-task]
  applies:
    - principle-design-for-verification
    - principle-design-for-performance
    - policy-code-correctness
    - policy-code-composition
    - policy-testing
    - policy-records
    - policy-authority
    - policy-delegation
---

# Specify

- **Reads:** the approved Plan, drafted Tasks, existing Specs, and current code.
- **Writes:** module Specs, refined Tasks, and the route.
- **Endpoint:** Specs with a passing independent check, and Tasks refined against them. Then stop.
- **Skills:** this playbook is only the outline. Before each step, open the `SKILL.md` of the
  skill it names, in the folder next to this playbook (`<skills-root>/NAME/SKILL.md`), and
  follow that method. Also open the principles and policies listed under its
  `metadata.applies`. Do not run a step from this outline alone.

Pursue exhaustive Invariant discovery: the goal is to rule out whole families of bugs. The
independent check must actively try to show the contract is incomplete.

## Steps

1. **Ground.** Run `change-impact` for current callers, contracts, reusable code, affected owners,
   and compatibility constraints. Reuse current findings.
2. **Specify behavior.** Run `to-spec` to record Requirements, Invariants, and test obligations
   from agreed intent. Keep unresolved choices explicit. Establish enough behavior to guide design;
   do not invent implementation choices to complete the contract. If the contract currently lives
   in exploration Markdown, move it into the Spec; the exploration stays supporting material.
3. **Explore implementation.** Run `to-design` against that Spec snapshot when the shape is
   consequential. Explore representations, algorithms, and enforcement to challenge the contract.
   When workload or budgets shape the choice, run `performance` in modeled mode. For empirical
   uncertainty, offer a `prototype`. Record design notes only when useful, and keep proposals
   distinct from binding obligations. A complete Spec does not need code or internal
   representations. Keep one active writer per file. When the user asked for implementation
   design, the result must include state ownership, the algorithm with its failure paths, and the
   composition of the parts; a Spec without them does not meet that request.
4. **Reconcile.** Return ambiguous, impossible, or changed guarantees to `to-spec`. Preserve agreed
   intent and approval gates. Revisit affected design after contract changes; repeat until
   behavior and design agree or an unresolved decision blocks the work. For large behavioral
   changes, recommend whether the user should approve the Spec before implementation.
5. **Check independently.** Run `check-spec` in a fresh context, never by the Spec's author. Return
   findings to the owning step and recheck affected sections after repair.
6. **Refine Tasks.** Run `to-task` to align acceptance and readiness with the checked Specs.
   Tasks touching an unresolved contract stay draft.
7. **Update the route.** Mark Specify done with the Spec paths.

If you delegate a step, follow `policy-delegation`: hand over installed skill paths, not names.

## Return

Spec paths and snapshot, behavioral and design verdicts, refined Task readiness, unresolved
obligations, and validation output. A valid Spec or passing design review is not product evidence.
Recommend `playbook-build` for ready Tasks. Do not start it.
