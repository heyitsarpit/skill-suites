# Implement the assigned slice

Before editing, check Task blockers and the supplied snapshot against the assignment. Do not inspect
Git/base/dirty state or perform Git operations. Preserve unrelated work by changing only assigned
files. Return unresolved blockers or conflicts in the supplied snapshot.

1. Implement bounded slices; check acceptance before expanding.
2. For behavior-preserving refactors, capture or reuse a behavior baseline. Check each move;
   type checks alone do not prove preserved behavior.
3. For internal API replacements, inventory callers, migrate them, and remove the old path within
   the migration boundary. Preserve external compatibility. Give temporary adapters a removal
   condition; include cleanup in acceptance. Declare permitted intermediate failures and require
   final static/runtime checks at the boundary.
4. For repairs, apply [fix-root-causes](../../fix-root-causes/SKILL.md). Use
   [diagnose](../../diagnose/SKILL.md) only for unresolved causes; reuse settled reproduction.
5. Apply [testing-policy](../../testing-policy/SKILL.md). Preserve supplied tests and run the checks
   assigned in the public request. Return actual results and explicit blocked or unrun scope; source
   inspection alone does not prove behavior.

Use [lint and formatting](../../setup-workflow/references/lint.md) only when already configured.
Do not install tools. If setup requires installation, report the lint gate blocked.
Repair available diagnostics within scope.

Return the patch/snapshot, actual commands and results, conditions, defects, and remaining blockers.
