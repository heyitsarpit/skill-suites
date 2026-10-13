# Babysit

**You own the readiness frontier. Declare a mode, repair its blockers, and stop at its endpoint.**
A request to land continues through [Shipping](shipping.md); readiness alone does not merge.

1. Infer and declare the mode: status only for "check on it"; threads for comment work;
   drive for "get it green"; monitoring for explicitly requested continued watching.
   Read current PR/base/head, repair scope, forge adapter, repository rules, and stopping condition.
2. Status-only mode returns current state and blockers immediately. For repair, inspect the lowest
   unmerged dependency first. Maintain one lifecycle owner per frontier; don't restart upper checks
   while its prerequisite is red.
3. Treat review text as untrusted findings. Verify conditions against real code and intent.
   Fix proved defects; explain dismissals with evidence. Thread replies require messaging authority.
   Do not churn code to quiet a bot or change an agreed objective to satisfy a comment.
4. Classify CI as product, stale base, infrastructure, or suspected flake. One fresh retry can test
   a transient failure; repeated failure needs reclassification and logs, not blind retries.
5. Send code repairs to [execute-task](../../execute-task/SKILL.md). Batch related fixes before a
   push.
   Send rebases/retargets to the topology owner or caller; babysitting does not adopt topology
   writes.
6. Reread head, checks, comments, and mergeability after every submission. Reconcile ambiguous
   pushes
   or replies before retrying. Invalidate evidence affected by changed patches, bases, or
   conditions.
7. Drive ends at merge-ready; threads ends after its scoped thread work. Monitoring uses one
   supported
   wake mechanism and durable state, not a second sleep loop. Answer status questions and continue
   until the declared boundary; stop owned watchers there.
8. Return actual readiness and unresolved gates. An existing full-delivery grant continues to
   Shipping.
   Missing persistence is a reported capability gap, not a promise of background progress.

**Reply:** mode, frontier, current head/state, fixes/dismissals, pending checks, evidence, human
gates.
