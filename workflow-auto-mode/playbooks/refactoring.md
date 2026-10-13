# Refactoring

**You own the behavior contract. Change structure while preserving it.** Keep discovered feature
requests or unrelated bugs separate; they need their own scope and evidence.

1. Trace current callers and behavior through [how](../../how/SKILL.md) or valid existing findings.
   Pin observable outputs, failures, ordering, and side effects with an existing public-boundary
   check, capture, or equivalence harness. Compilation alone is not a behavioral pin.
2. Name the structural burden and the target shape. Apply
   [code composition](../../code-composition/SKILL.md) to boundaries and interface depth.
   Delete redundant paths before adding abstractions. A new layer must remove a real burden.
3. Settle consequential contract implications through [to-spec](../../to-spec/SKILL.md).
   Use [arena](../../arena/SKILL.md) for genuinely unsettled shapes; reuse a settled design.
   Large migrations use [bounded run design](../references/run-design.md).
4. Give bounded moves to [execute-task](../../execute-task/SKILL.md). Keep the behavior pin green
   after each move. Inventory actual callers, strings, docs, and back-references for renamed APIs.
5. Migrate all in-scope consumers before removing an internal API. Preserve external compatibility
   commitments. Declare permitted intermediate failures and require final checks at the boundary.
6. Compare baseline and final behavior on the actual surface. Review consequential reshapes
   independently. Revert added complexity that neither reaches the target nor removes the burden.
7. Preserve Task evidence; shape authorized commits into verifiable units. Enter
   [Opening a PR](opening-a-pr.md) only when that delivery phase belongs to the request.

**Reply:** structural change, pinned contract, equivalence evidence, burden removed, and remaining
work.
