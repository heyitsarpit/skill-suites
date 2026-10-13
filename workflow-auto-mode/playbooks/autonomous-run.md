# Autonomous run

**You own the exit condition. Define done, then drive to it without routine human handoffs.**
Use for one target, including "run until done", "keep working", and a user returning to review
later.

1. Read the conversation, settled Plan/Spec/Task, allowed actions, budget, and stop signal.
   State a checkable predicate. Reuse aligned intent; ask only for unresolved reserved choices.
2. Select the task's actual playbook and conditional phases. Foreground execution needs no
   scheduler.
   For an event wait or cross-session run, verify supported wake and restart tools before promising
   it.
3. Run one bounded unit. Inspect the artifact and decisive evidence. Keep verified progress; archive
   and remove only rejected attempt changes. Do not stack untested fixes or weaken the predicate.
4. Resolve within-scope tooling, verification, drift, and product failures yourself. Give separate
   fixes their own checks. Park unrelated discoveries; return to the original target.
5. Preserve the decision trail in owning Tasks and linked supporting artifacts after meaningful
   units:
   revision, change/reason, check, verdict, remaining work, next action, and remaining budget.
   On restart, reconcile actual Git, runtime, and worker state before continuing.
6. Continue ready work. Wait through one supported event/wake mechanism only when needed.
   Answer user questions without abandoning the run. A plateau calls for a bounded pivot.
7. End at the predicate, requested boundary, budget, or demonstrated dead end. Propagate stop to
   every
   worker and owned wakeup. Preserve a usable checkpoint and report any unsupported continuation.

**Reply:** predicate state, verified progress, rejected approaches, actual revision, trail,
remaining work.
