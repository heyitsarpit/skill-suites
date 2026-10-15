# Asset preview shared loads

All service records and code below are original fictional teaching inputs, not executed captures.
The schedule fixes synchronization order; source inspection supplies predictions, not measurements.

## Conversation

Developer: "A preview load runs again after the first request. Is the cache broken?"
Maintainer: "We have a shared-load table, no durable cache. The current code and approved Spec
 disagree at completion. Explain that disagreement; do not select a redesign."
Developer: "I need the consumer journey now, including the completion window."

## Current code: share.logic

This bounded pseudocode is the entire relevant normal-return path. Table access is locked.
Wait gates establish visibility of the stored result. A record remains addressable until deletion.

```text
load(key, work):
  lock table
  if table contains key:
    record = table[key]
    unlock table
    wait until record.ready
    return record.value, record.error
  record = {ready: false}
  table[key] = record
  unlock table
  record.value, record.error = work()
  record.ready = true; wake waiters
  lock table
  delete table[key]
  unlock table
  return record.value, record.error
```

Different keys can have different owners running at once. A caller that joins uses the owner's
result; its own `work` function is not run. Ready records can be joined before deletion.

## Debugger schedule

Start with an empty table. All callers use key `asset:7`.
A's work is held, then returns `("preview-v1", nil)`.
B's work would return `("preview-v2", nil)` if invoked.
C's work would return `("preview-v3", nil)` if invoked.
D's work returns `(nil, "origin offline")` if invoked.

1. Stop S1: A entered and installed R1; A's work is held.
2. Stop S2: B entered while A is held; B reached its wait.
3. Stop S3: A stored its result and woke B; pause A before the deletion lock.
   Let B return, then let C enter and return before resuming A.
4. Stop S4: resume A through deletion and return; table is now empty.
5. Stop S5: D enters after S4 and runs through completion and deletion.
   A new E enters after D returns; E's work would return `("preview-v5", nil)`.
   Explain whether E's work runs, but stop before E completes.

## Approved Spec: PreviewSharing S8

Status: approved intended contract; still unresolved against current code.
For an overlapping load, use one owner's value and error for all callers.
Retire the keyed record before waking waiters. A caller admitted after publication must begin a
new load, even if an earlier caller has not returned. Retain neither successes nor failures as a
persistent cache. No superseding decision is supplied.

## Supplied how findings

H1, share.logic: lock admission, install once, unlock during work, join via the ready gate.
H2, share.logic: store value/error, wake, then delete. S3 exposes a completed but keyed record.
H3, share.logic: after deletion, a new caller installs a new record and invokes its own work.
These are static predictions for the stated normal-return schedule, not an executed trace.

## Supplied why findings

W1, subsystem API note: "Sharing concurrent requests avoids duplicate origin work for one key."
This is direct recorded rationale for sharing; it does not establish a speedup magnitude.
W2, current code plus API note: keeping only an in-flight record appears consistent with reuse
being limited to overlapping calls. This is an inference, not a recorded historical decision.
W3, bounded archive search: the supplied introducing-change summary says only "add shared loads".
The supplied Plan index has no completion-order decision. The local note index has no matching
entry. No historical explanation for wake-before-delete was found in those supplied records.
The approved Spec sets a commitment; it does not explain the historical current-code choice.
