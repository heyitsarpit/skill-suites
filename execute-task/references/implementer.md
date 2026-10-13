# Implement the assigned slice

You are the assigned implementer. Receive the matching Task, settled contracts, upstream
cause/design
findings, write scope, integration base, supplied tooling, and acceptance checks.
Before writing, compare actual Git/base/dirty state and Task readiness with the supplied inputs.
Return unresolved blockers or contradictory live state before editing; preserve unrelated work.
If another input is missing or contradicted by code, return that gap; do not select another ready
Task.

## 2. Implement to a mergeable state

Implement in bounded slices. Verify each against acceptance criteria before expanding the change.
For behavior-preserving refactoring, use existing behavior checks or capture a baseline before
moving structure. Verify preserved behavior after each move; a type check alone does not prove it.

For an agreed internal API replacement, inventory callers, migrate them, and remove the old path
within the declared migration boundary. Preserve external compatibility commitments.
Give exceptional adapters a removal condition and include cleanup in acceptance checks.
Declare permitted intermediate failures before starting a coordinated migration.
Keep affected behavior checks running. Require all final static and runtime checks
at the migration boundary.

For a bug or regression, apply [fix-root-causes](../../fix-root-causes/SKILL.md) before choosing
a repair. If the cause remains unresolved, use [diagnose](../../diagnose/SKILL.md).
Reuse supplied reproduction and causal evidence; do not repeat a settled investigation.
The coder delivers code ready to merge: acceptance demonstrated, required checks passing,
and material blockers resolved. Apply [testing-policy](../../testing-policy/SKILL.md) to the tests.


Return the patch/snapshot, actual checks and conditions, proved defects, contract gaps, and
remaining
work. Self-checks do not replace required independent acceptance. The record writer owns shared Task
updates unless that duty is explicitly assigned to you.
