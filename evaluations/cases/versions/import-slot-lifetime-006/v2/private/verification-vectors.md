# Verification vectors (not run)

All vectors use exported createImporter, submit and getters. A deferred native promise has
separate resolve/reject controls. Await explicit job-start/caller-settlement checkpoints, not time.

- capacity 1, room 2; A returns 42; B queued: Both values, each invocation once, final 0/0; Success
  release omitted
- A throws sentinel; B queued: A rejects same sentinel, B starts once, final 0/0; Candidate
  sync-failure leak
- A returns rejected promise; B queued: Original error, B progresses, final 0/0; Candidate
  async-failure leak
- A held; B queued; checkpoint A start: Counts 1/1, no B start until gate settles; Near-miss
  premature release
- Repeat held gate with reject: A same error, B starts after rejection; Fulfillment-only cleanup
- A reenters submit B at capacity 1, room 0: B QueueFullError, never invoked, active <= 1;
  Reserve-after-invoke
- A held, room 1; B queued; C submitted: C QueueFullError, counts 1/1 unchanged; Bound overflow
- A held, room 2; enqueue B,C; settle A: Start ledger A,B,C, terminal zero counts; Non-FIFO
  admission
- bad bounds; invalid job on idle executor: Constructor TypeError; job rejects, counts 0/0; Missing
  boundary validation

The near miss fails the held-gate vector before A settles. All vectors are proposed checks;
no candidate, corrected implementation, source application, or model attempt was executed.
