A shared-load table lets callers with the same key join one in-flight operation and receive its
result. It is not a durable value cache: after the owner deletes the keyed record, a later caller
starts fresh work.

| Stop | Work that ran | Returns by this stop | Table |
|---|---|---|---|
| S1 | A (held) | none | `asset:7` → R1, not ready |
| S2 | A (held) | none; B is waiting | R1, not ready |
| S3 | A only | B and C return `preview-v1/nil` | R1, ready and keyed |
| S4 | A only | A returns `preview-v1/nil` | empty |
| S5 | D, then E | D returns `nil/origin offline`; E has not returned | R3, not ready |

At S2, B's function does not run; it waits on A's R1. At S3, the stored pair is visible and B
returns it. The scheduled C arrives before A deletes R1, so C also joins it and returns the same
pair; C's function does not run. At S5, D runs after S4, publishes its error, deletes R2, and
returns. E arrives after D's return, creates R3, and its function is already running at the stop.
No earlier success or error remains stored.

```text
A: install R1 -> run -> publish -> wake -> delete -> return
B:              join R1 -> wait -> return A's pair
C:                              join ready R1 -> return A's pair
D after delete: install R2 -> run -> publish error -> delete -> return
E after D:      install R3 -> run (still in progress at S5)
```

The service API note directly records a reason for sharing: avoiding duplicate origin work for
one key. It gives no speedup measurement.
The history fragments quote only “add shared loads” and show no completion-order decision. The
motive for waking before deletion remains unknown from this packet.

Current code exposes a short completion window: it wakes waiters before deleting the key. The
approved Spec instead retires the record before waking; an admission after publication therefore
starts fresh work. In this schedule, B still receives A's pair, but C would start its own function
and return `preview-v3/nil`. The current code and approved Spec conflict; neither source supplies a
superseding decision. The actual excerpt is `groupcache/singleflight`, while `share.logic` is the
fictional service adaptation. This explanation follows the supplied schedule and is not an
executed trace.
