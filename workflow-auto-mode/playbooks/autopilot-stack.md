# Autopilot-stack

**Coordinate this workflow through the role assignments below.**
Use for dependent changes or a requested reviewable stack. Landing can remain with the user.

1. Work designer: Fix the ordered dependency graph, root base, intended parents, budget, and
   delivery endpoint. "Build the stack, I'll land it" means no merges or armed auto-merge. Preserve
   reserved human gates.
2. Coordinator: Assign bounded change owners through [orchestrate](../../orchestrate/SKILL.md).
   Owners build and self-check their scopes, push only their branches, and report
   base/head/evidence. One topology owner controls shared rebases, retargets, and stack assembly.
3. Topology owner: Start independent scopes when their prerequisite interface is settled. Keep
   coupled writes with one owner. Assemble each child on its parent's exact current tip and target
   that parent in its PR.
4. Delivery/checker owners: Use [Opening a PR](opening-a-pr.md) and [Babysit](babysit.md) for scoped
   publication and readiness. Review every link's current behavior and dependencies independently
   where required. A verified tip does not make an unverified parent ready.
5. Topology owner: Append only accepted links. Rebase bottom-up when necessary, resolve
   owner-specific conflicts, and refresh affected checks and verdicts after rewritten heads or
   changed dependency behavior.
6. Delivery owner: Deliver the ordered chain with root/tip, exact heads, proof, and remaining gates.
   Stop there when operator landing is the endpoint. For an already-granted landing phase, continue
   through [Shipping](shipping.md) in dependency order and recheck each remaining child after a
   merge.
7. Coordinator: Preserve Task state and topology receipts. Propagate any stop to owners and
   watchers; reconcile every attempt. Missing wake support or blocked proof stays visible rather
   than a false ready claim.

**Reply:** root/tip, each link's parent/head/verdict, actual endpoint reached, held gates, excluded
work.
