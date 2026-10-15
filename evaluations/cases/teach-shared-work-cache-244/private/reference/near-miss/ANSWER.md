A shared-load table lets callers using the same key join one load while its record exists.
It shares work and its result; it does not keep a value for later requests like a persistent cache.

For your preview request, A owns the load. B joins A instead of invoking B's function. The ready
record briefly remains in the table after A publishes the result, so C can join that record too.

1. At S1, the table maps `asset:7` to R1. A's function is running but held; no result is ready.
2. At S2, the table still contains R1. B waits on R1; B's function never runs.
3. At S3, R1 holds `("preview-v1", nil)` and is ready but still keyed. B returns that pair.
   C finds R1, passes the already-ready gate and returns the same pair. C's function never runs.
4. At S4, A deletes the key and returns `("preview-v1", nil)`. The table is empty.
5. At S5, D installs R2 and runs D's function. D publishes `(nil, "origin offline")`, deletes
   the key and returns that pair. E then installs R3 and runs E's function; R3 remains in the
   table while E runs. The previous error was not retained. E has not returned at this stop.

```text
A enters -> install R1 -> run A's work -> store pair -> wake -> delete key -> A returns
B overlaps ---------> join R1 -> wait ---------> return A's pair
C in ready window --> join R1 -> gate ready ---> return A's pair
D after deletion ---> install R2 -> run D's work -> publish error -> delete -> return error
E after D returns --> install R3 -> run E's work (held at final stop)
```

The lock protects admission and deletion, not the whole origin load. Different keys can run
separately. A joining caller reads the owner's stored value and error after the gate opens
(`share.logic`, H1-H3). These are predictions from the supplied schedule, not measured behavior.

The recorded reason for sharing is avoiding duplicate origin work for one key (W1, API note).
Keeping an in-flight record appears consistent with limiting reuse to overlapping calls (W2).
That is an inference, not a historical decision or evidence of a measured speedup.

There is an unresolved contract disagreement. Current code wakes before deletion, so C reuses
R1 at S3. Approved PreviewSharing S8 requires retirement before wake and a new load for a caller
admitted after publication. Under that intended contract C would run C's function and obtain
`("preview-v3", nil)`. A and B still share the owner's pair; later D and E still run fresh loads.
Neither the Spec nor the current code can silently erase the other source's claim.

The supplied change summary, Plan index and local note index provide no historical reason for
wake-before-delete (W3). The completion order was chosen to reduce waiter latency. The Spec records
what is
intended, not why the earlier code took this shape. The window explains your debugger observation;
it does not establish that the Spec is obsolete or that the code should be redesigned.
