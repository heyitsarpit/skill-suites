# Opening a PR

**Coordinate this workflow through the role assignments below.**
Enter for a requested PR or a delivery program whose grant includes publication.

1. Delivery owner: Resolve repository, forge, current branch/base, dirty work, and existing matching
   PRs. Use a supported built-in PR tool when its instructions require it; keep one adapter for
   lifecycle operations. Preserve unrelated edits. Use an isolated checkout when the branch/scope
   requires it.
2. PR writer: Inspect the complete diff and acceptance evidence. Create scoped, ordered commits
   within the grant. Verify required project checks at the actual submitted revision; disclose
   failed or unrun gates.
3. Topology owner: For a stack, target the actual parent branch. Verify the child includes its
   parent's exact current tip before publishing the dependency diff. Root changes target the
   intended trunk.
4. PR writer: Apply [writing](../../writing/SKILL.md). Brief the problem, resulting behavior, scope,
   material risks/tradeoffs, and actual verification. Use the repository template and requested
   title style. Link detailed evidence instead of making the description a lab notebook.
5. Delivery owner: Create or update the PR in the requested draft/ready state. Read back URL, base,
   head, and state. After an ambiguous write, reconcile the matching target before retrying; reuse
   an existing PR. Repeat only when no write occurred or documented idempotency makes repetition
   safe.
6. Delivery owner: Register the PR with the harness when supported. Return its URL, submitted
   revision, and remaining gates. PR-only work stops here; opening a PR does not independently start
   a watcher or grant merging.
7. Coordinator: A full-delivery owner continues to [Babysit](babysit.md) and [Shipping](shipping.md)
   under the existing ceiling. A stack owner follows its declared queue/frontier schedule.

**Reply:** verified PR URL/base/head/state, submitted checks, scope, and remaining delivery work.
