# Worktree cleanup

**You own the inventory and preservation gate. Remove only eligible, authorized resources.**
A stale-looking checkout may still hold active work or a worker's unique state.

1. Read actual Git worktree and branch inventories, dirty/untracked state, merge ancestry, and
   current
   PR status. Measure requested disk usage when relevant. Derive paths from inventory, not guesses.
2. Identify active, pinned, shared, and delegated checkouts through supported state or bounded
   evidence.
   If activity cannot be established, leave that candidate unresolved rather than calling it safe.
3. Classify each candidate as active, dirty/unpushed, merged, abandoned, or uncertain. Show what
   would be lost. Obtain a decision at any unresolved loss boundary; preserve unrelated work.
4. Use the harness's managed archive/remove mechanism when available. For ordinary Git worktrees,
   preserve authorized recovery state and use the standard worktree lifecycle. Do not force-remove
   a checkout just because normal removal refused it.
5. Delete branches only within the stated scope. Verify retained commits/recovery artifacts and the
   surviving worktree inventory afterward. Report removal separately from reclaimed bytes.
6. Simulators or caches are separate named targets when requested. Apply the same usage/ownership
   gates; do not sweep unrelated application state under checkout cleanup.

**Reply:** removed resources, measured space when relevant, preserved work, and held
candidates/reasons.
