# Refactoring

**Coordinate this workflow through the role assignments below.** Keep discovered feature
requests or unrelated bugs separate; they need their own scope and evidence.

1. Investigator: Trace current callers and behavior through [how](../../how/SKILL.md) or valid
   existing findings. Pin observable outputs, failures, ordering, and side effects with an existing
   public-boundary check, capture, or equivalence harness. Compilation alone is not a behavioral
   pin.
2. Composition designer: Name the structural burden and the target shape. Apply [code
   composition](../../code-composition/SKILL.md) to boundaries and interface depth. Delete redundant
   paths before adding abstractions. A new layer must remove a real burden.
3. Designer: Settle consequential contract implications through [to-spec](../../to-spec/SKILL.md).
   Use [arena](../../arena/SKILL.md) for genuinely unsettled shapes; reuse a settled design. Large
   migrations use [bounded run design](../references/run-design.md).
4. Coordinator: Assign bounded moves through [execute-task](../../execute-task/SKILL.md). The
   implementer keeps the behavior pin green and inventories callers, strings, docs, and
   back-references for renamed APIs.
5. Implementer: Migrate all in-scope consumers before removing an internal API. Preserve external
   compatibility commitments. Declare permitted intermediate failures and require final checks at
   the boundary.
6. Checker: Compare baseline and final behavior on the actual surface. Review consequential reshapes
   independently. Return unjustified complexity to the implementer for removal and rechecking.
7. Record/delivery writer: Preserve Task evidence; shape authorized commits into verifiable units.
   Enter [Opening a PR](opening-a-pr.md) only when that delivery phase belongs to the request.

**Reply:** structural change, pinned contract, equivalence evidence, burden removed, and remaining
work.
