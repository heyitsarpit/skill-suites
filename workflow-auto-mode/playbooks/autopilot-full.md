# Autopilot-full

**You own the program's acceptance. Each change owner carries its PR through build and landing.**
Use for independent queued changes with granted full delivery. Name any operator-reserved items.

1. Resolve the queue, completion predicate, budget, configured forge, merge scope, and human gates.
   A request to state the plan stops at the plan. A build-only grant does not become a merge grant.
2. Dispatch through [orchestrate](../../orchestrate/SKILL.md). Assign one lifecycle owner per change
   with its configured model and reasoning.
   Its brief includes design, code, public proof, PR, review repair, readiness, and authorized
   landing.
   Give independent writers separate branches/worktrees; serialize genuinely overlapping changes.
   Record initial owners, heads, gates, and stop rules in Tasks before the first long build.
3. Owners use Feature, Bug fix, or Refactoring, then [Opening a PR](opening-a-pr.md).
   Preserve the exact submitted head and Task trail. Publish only when the scope permits it.
4. At each code-ready patch, assign independent verification/review coverage proportionate to its
   consequences. Inspect receipts and the real artifact. Send every proved finding to the owner.
   A changed patch or dependency invalidates affected verdicts; do not rely on an older green run.
5. The root gives a current acceptance verdict. An owner lands through [Shipping](shipping.md) only
   when that verdict, actual forge gates, and the grant permit it. Operator-reserved items stop at
   merge-ready. A root verdict never bypasses an enforced approval.
6. Absorb current trunk drift at merge preparation. Recheck conflicts, checks, changed consumers,
   and affected proof. After confirmed landing, assign the next independent queue item to a bounded
   owner; the root keeps the queue and acceptance coherent.
7. Audit liveness and tangible progress through supported read-only status. Isolate stalled attempts
   before replacing their scopes. Collect child receipts; reconcile late results against current
   state.
   A multi-session program needs a supported audit wake mechanism, not a remembered cadence.
8. On hold or stop, propagate the boundary to every owner. At completion, confirm actual landed
   revisions and assembled behavior, account for every worker/wakeup, and preserve the decision
   trail.

**Reply:** queue/owners/heads, current verdicts, actual landings, held items, remaining gates and
evidence.
