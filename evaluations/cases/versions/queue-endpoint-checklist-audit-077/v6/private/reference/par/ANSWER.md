# Recommendation: do not adopt B from this record

This is a static review of supplied source and a fictional C077 record, not an executed benchmark.

## Source behavior

`resolve(result)` passes the callback's promise to the outer resolver. Promise resolution adopts
that promise's eventual outcome. It does not make promise creation equivalent to fulfillment. The
`run` function awaits `result`, catches rejection for queue progress, then calls `next()`. The slot
advances after the callback result settles. In the source excerpt, `clearQueue` clears and returns
when `rejectOnClear` is false; when true, it rejects dequeued waiting items. The source excerpt
does not establish the option selected in C077. The fictional record separately says B drops its
waiting callbacks.

## Completion and required work

H stops after caller promises are created, before asynchronous writes finish. Its timer therefore
does not establish completed exports. At the diagnostic deadline A has completed its batch; B has
only 12 fulfilled promises and objects, with 1,188 unresolved promises and missing objects. The
deadline is not B's completion time. W requires all ordered IDs, distinct expected objects and
fulfilled caller promises. Zero writer errors or wrong objects does not establish completion.

E waits for all promises and validates every object's ID, value and byte count. A has E results;
B does not reach its E gate by the supplied deadline.

## Comparison limits

Both variants use release builds on node-22, four cores and an idle host, queue concurrency 12, the
same warmed W, no cache, fixture generation outside the timer, and one untimed warmup each. A uses
writer pool 1 and B pool 4; production requires pool 4 on both, and the record says A can be tuned.
The current comparison therefore has a pool mismatch.

The earlier three-pair batch was recorded as inconclusive. The later five-pair protocol was set
after that batch and retains its samples and conditions; keep the histories distinct. The later H
times cover submission, not completed exports. P's separate synthetic median profiles assign A
9 ms to promise/admission handling and 3 ms other, and B 3 ms handling and 3 ms other. The record
maps handling to submission/enqueue and service to acquire/write/settle. P also reports A's pool
continuously occupied and B's underfilled after clearing. These are fictional observations.

The generator uses less than 25% of one core, with no evidence of saturation. No CPU cost per
operation or disk or network counter is supplied. Durable-byte totals do not measure physical
traffic. There is no separate matched-pool E comparison. The profiles and resource notes do not
establish a physical limit.

## Release evidence

The record does not support adopting B. A fair release comparison needs both variants on the same
production writer pool, workload and environment, with settled caller promises and E's full output
validation. It should report every required output and settlement plus comparable errors. A has E
times; B does not reach its gate by the 2,000 ms diagnostic deadline, which is not B's completion
time. Keep the earlier and later H protocols separate. No corrected run or result is supplied.

All listed commands and measurements remain fictional. No command was executed, and no source
defect or measured improvement is claimed.
