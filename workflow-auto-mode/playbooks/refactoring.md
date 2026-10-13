# Refactoring

Keep discovered feature requests or unrelated bugs separate; they need their own scope and evidence.

1. `agent:source-investigator`: Trace current callers and behavior through [how](../../how/SKILL.md)
   or valid existing findings. Pin observable outputs, failures, ordering, and side effects with an
   existing public-boundary check, capture, or equivalence harness. Compilation alone is not a
   behavioral pin.
2. `agent:composition-designer`: Name the structural burden and the target shape. Apply [code
   composition](../../code-composition/SKILL.md) to boundaries and interface depth. Delete redundant
   paths before adding abstractions. A new layer must remove a real burden.
3. `agent:composition-designer`: Hand consequential contract implications to `agent:spec-author`
   through [to-spec](../../to-spec/SKILL.md). Use [arena](../../arena/SKILL.md) for genuinely
   unsettled shapes; reuse a settled design. Large migrations use [bounded run
   design](../references/run-design.md).
4. `agent:workflow-coordinator`: Assign bounded moves through
   [execute-task](../../execute-task/SKILL.md). The `agent:implementer` keeps the behavior pin green
   and inventories callers, strings, docs, and back-references for renamed APIs.
5. `agent:implementer`: Migrate all in-scope consumers before removing an internal API. Preserve
   external compatibility commitments. Declare permitted intermediate failures and require final
   checks at the boundary.
6. `agent:acceptance-checker`: Compare baseline and final behavior on the actual surface. Review
   consequential reshapes independently. Return unjustified complexity to the `agent:implementer`
   for removal and rechecking.
7. `agent:record-writer`: Preserve Task evidence. `agent:delivery-operator` shapes authorized
   commits into verifiable units and enters [Opening a PR](opening-a-pr.md) only when that delivery
   phase belongs to the request.

**Reply:** structural change, pinned contract, equivalence evidence, burden removed, and remaining
work.
