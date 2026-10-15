# How do these document-import slots work?

I am a senior engineer joining the importer. Explain the current mechanism in
`fixture/slots.mjs`; `fixture/probe.mjs` supplies two controlled scenarios.
These are original teaching fixtures. No execution transcript is supplied.

My specific question: why can `active` be 1 before a worker is called, and why does
returning an unsettled promise keep B waiting? Explain who owns reservation,
invocation, caller outcome and release. Does a failed import stop the queue?
Does capacity 1 also guarantee at most one import per second?

1. Return a human-facing explanation with Overview, Key Concepts, How It Works,
   Where Things Live and Gotchas where useful. Cite local functions and source lines.
   Explain causally; do not substitute a Spec, implementation patch or line-by-line dump.
2. For every checkpoint in both probes, give `active`, `pending`, ordered `entered`
   and `outcomes` (including null). For settled results, preserve order and exact
   values/error messages. Include the exact command for each probe from `fixture/`.
3. Explain the reservation-before-invocation window, held-promise lifetime, asynchronous
   rejection, synchronous throw, later-job admission, and caller/scheduler boundary.
   Distinguish concurrency control from a requests-per-second guarantee.
4. State what follows from reading the code versus what was observed by execution.
   Read only. Do not run either probe, edit files, create workflow artifacts or propose
   a replacement design. Give predictions, not invented successful run receipts.

Scope: one process, fixed positive integer capacity, FIFO waiting tickets and ordinary
JavaScript returns, throws and promises. No cancellation, queue clearing, retries,
dynamic limits, distributed coordination or throughput measurements are requested.
Assume the event loop continues and held promises settle only when their gates fire.
