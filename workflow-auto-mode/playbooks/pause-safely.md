# Pause safely

**You own the clean stop. Propagate the boundary and leave state a cold-start owner can resume.**
A user stepping away while asking you to continue is not a pause.

1. Stop new dispatch and propagate hold/stop to owned workers and wakeups. Finish or back out of the
   current atomic step safely. Isolate any writer that cannot be stopped before releasing its scope.
2. Follow [the checkpoint method](../../orchestrate/references/pause.md).
   Preserve source, patches, captures, and receipts without disturbing unrelated work.
   Commit only when already authorized; a pause does not grant publication or merge permission.
3. Record intent, grant, actual revision, dirty paths, completed checks and limits, running
   resources,
   pending gate, exact next action, and remaining budget in existing owning records or resume
   material.
4. Reconcile late results before marking them usable. Account for every attempt as terminal or
   explicitly handed off. A checkpoint records a stop, not completion.
5. Return the checkpoint. On continuation, use [Session pickup](session-pickup.md) to reconcile live
   state before resuming the incomplete gate.

**Reply:** stop boundary, preserved paths/revision, worker/wakeup state, pending gate, first resume
action.
