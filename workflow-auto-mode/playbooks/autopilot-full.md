# Autopilot-full

**Coordinate this workflow through the role assignments below.**
Use for independent queued changes with granted full delivery. Name any operator-reserved items.

1. Coordinator: Resolve the queue, completion predicate, budget, configured forge, merge scope, and
   human gates. A request to state the plan stops at the plan. A build-only grant does not become a
   merge grant.
2. Coordinator: Dispatch through [orchestrate](../../orchestrate/SKILL.md). Assign one lifecycle
   owner per change with its configured model and reasoning. Its brief assigns design,
   implementation, proof, records, and delivery duties explicitly. A lifecycle owner performs
   assigned specialist work; it never supplies its own independent gate. Give independent writers
   separate branches/worktrees; serialize genuinely overlapping changes. Assign the record writer
   initial owners, heads, gates, and stop rules before the long build.
3. Lifecycle owner: Owners use Feature, Bug fix, or Refactoring, then [Opening a
   PR](opening-a-pr.md). Preserve the exact submitted head and Task trail. Publish only when the
   scope permits it.
4. Acceptance checker: At each code-ready patch, assign independent verification/review coverage
   proportionate to its consequences. Assess receipts and the real artifact; return a revision-bound
   verdict. Send every proved finding to the owner. A changed patch or dependency invalidates
   affected verdicts; do not rely on an older green run.
5. Coordinator: The acceptance checker gives a current verdict. An owner lands through
   [Shipping](shipping.md) only when that verdict, actual forge gates, and the grant permit it.
   Operator-reserved items stop at merge-ready. A checker verdict never bypasses an enforced
   approval.
6. Lifecycle owner: Absorb current trunk drift at merge preparation. Checkers refresh affected
   verdicts after changes. After confirmed landing, the coordinator assigns the next queue item and
   keeps gate identities current.
7. Coordinator: Audit liveness and tangible progress through supported read-only status. Isolate
   stalled attempts before replacing their scopes. Collect child receipts; reconcile late results
   against current state. A multi-session program needs a supported audit wake mechanism, not a
   remembered cadence.
8. Coordinator: On hold or stop, propagate the boundary. At completion, obtain checked
   landing/assembly receipts, account for every worker/wakeup, and have the record writer preserve
   the decision trail.

**Reply:** queue/owners/heads, current verdicts, actual landings, held items, remaining gates and
evidence.
