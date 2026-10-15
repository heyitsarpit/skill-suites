# Verdict: do not adopt B from this record

This is a source-grounded static review of a fictional C077 record, not an executed benchmark.
The supplied implementation excerpt and the synthetic observations support these findings.

1. **Limiter contract.** `resolve(result)` passes the callback's promise to the outer resolver.
   Promise resolution adopts that promise's eventual outcome; it does not turn promise creation into
   fulfillment. `run` awaits `result`, catches its rejection for internal queue progress, then calls
   `next()`. The active slot advances after the callback result settles. In the clear excerpt, the
   `rejectOnClear` false branch clears the queue and returns; the true branch rejects each dequeued
   waiting item. The excerpt does not establish which option C077 selected.
2. **Timed work.** The fictional H timer stops after caller promises are created and reports
   submitted count. Its H ledger has no fulfilled promises or durable objects at that point. It
   therefore does not establish completed exports. At the diagnostic deadline A has its full
   completed batch while B has only 12 completed objects and 1,188 unresolved promises. The
   deadline does not supply B's completion time.
3. **Required work.** W requires all 1,200 ordered IDs, distinct 1,000-byte objects and fulfilled
   promises. The synthetic B record drops 1,188 waiting callbacks; later it still lacks those
   outputs and promises. Zero write errors, duplicates, wrong objects or cache hits do not establish
   equal completion. E validates every object only after all promises fulfill; B has no E result.
4. **Comparison evidence.** A uses writer pool 1 and B uses production pool 4, although production
   requires pool 4 for both and the record gives no capacity reason A could not be tuned. The
   synthetic admission profile, service observations, timings, samples and host/resource facts are
   not independent measurements of a matched consumer comparison. Keep the earlier three-pair
   batch and the later five-pair protocol separate. The generator's reported CPU use does not show
   saturation; no CPU cost per operation or disk/network counters establish a physical limit.
5. **Release gate.** The record does not support “B completes 1,200 exports twice as fast.” Before
   adoption, compare A and B on the same production pool, W and environment, with the timed work
   including settled caller promises and E's exact-output validation. Require all 1,200 expected
   objects and settlements with comparable error counts, and retain both sampling histories without
   pooling changed protocols. No corrected run or result is supplied.

All C077 commands and measurements remain fictional. No command was executed and no source defect
or measured improvement is claimed.
