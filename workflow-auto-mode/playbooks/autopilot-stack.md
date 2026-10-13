# Autopilot-stack

Use for dependent changes or a requested reviewable stack. Landing can remain with the user.

1. `agent:task-designer`: Fix the ordered dependency graph, root base, intended parents, budget, and
   delivery endpoint. "Build the stack, I'll land it" means no merges or armed auto-merge. Preserve
   reserved human gates.
2. `agent:workflow-coordinator`: Assign bounded `agent:implementer` assignments through
   [orchestrate](../../orchestrate/SKILL.md). Each builds and self-checks its scope, pushes only its
   branch, and reports base/head/evidence. One `agent:delivery-operator` controls shared rebases,
   retargets, and stack assembly.
3. `agent:workflow-coordinator`: Release independent scopes when their prerequisite interface is
   settled; keep coupled writes with one owner. `agent:delivery-operator` assembles each child on
   its parent's exact current tip and target that parent in its PR.
4. `agent:delivery-operator`: Use [Opening a PR](opening-a-pr.md) and [Babysit](babysit.md) for
   publication and readiness. `agent:acceptance-checker` checks every link's behavior and
   dependencies where required. A verified tip does not make an unverified parent ready.
5. `agent:delivery-operator`: Append only accepted links. Rebase bottom-up when necessary, resolve
   owner-specific conflicts, and refresh affected checks and verdicts after rewritten heads or
   changed dependency behavior.
6. `agent:delivery-operator`: Deliver the ordered chain with root/tip, exact heads, proof, and
   remaining gates. Stop there when operator landing is the endpoint. For an already-granted landing
   phase, continue through [Shipping](shipping.md) in dependency order and recheck each remaining
   child after a merge.
7. `agent:record-writer`: Preserve Task state and topology receipts. `agent:workflow-coordinator`
   propagates stop to owners and watchers; reconcile every attempt. Missing wake support or blocked
   proof stays visible rather than a false ready claim.

**Reply:** root/tip, each link's parent/head/verdict, actual endpoint reached, held gates, excluded
work.
