# Refactoring

Capture current behavior, settle changed boundaries, refactor, then prove behavioral equivalence.
Keep unrelated feature requests and bugs in separate scope.

1. `agent:source-investigator`: Use [runtime exploration](../../how/references/explorer-prompt.md)
   for missing caller/behavior facts; reuse valid findings. Pin outputs, failures, ordering, and
   side effects with an
   existing public-boundary check, capture, or equivalence harness. Compilation alone is not a
   behavioral pin.
2. `agent:composition-designer`: Name the structural burden and the target shape. Apply [code
   composition](../../code-composition/SKILL.md) to boundaries and interface depth. Delete redundant
   paths before adding abstractions. A new layer must remove a real burden.
3. `agent:composition-designer`: Return consequential contract implications to the coordinator
   for [to-spec](../../to-spec/SKILL.md). `agent:spec-author` receives
   [author guidance](../../to-spec/references/spec-author.md). Request Arena for unsettled shapes or
   bounded run design for large migrations; reuse settled design.
4. `agent:workflow-coordinator`: Assign bounded moves through
   [execute-task](../../execute-task/SKILL.md). Give `agent:implementer`
   [its method](../../execute-task/references/implementer.md); it keeps the behavior pin green
   and inventories callers, strings, docs, and back-references for renamed APIs.
5. `agent:implementer`: Migrate all in-scope consumers before removing an internal API. Preserve
   external compatibility commitments. Declare permitted intermediate failures and require final
   checks at the boundary.
6. `agent:acceptance-checker`: Apply [Task acceptance
   checking](../../execute-task/references/task-checker.md).
   Compare baseline and final behavior; request independent review through the coordinator when
   required. Return unjustified complexity to the `agent:implementer`
   for removal and rechecking.
7. `agent:record-writer`: Preserve Task evidence. `agent:delivery-operator` shapes authorized
   commits into verifiable units and enters [Opening a PR](opening-a-pr.md) only when that delivery
   phase belongs to the request.

**Reply:** structural change, pinned contract, equivalence evidence, burden removed, and remaining
work.
