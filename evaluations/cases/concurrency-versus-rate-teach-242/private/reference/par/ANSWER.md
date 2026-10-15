A concurrency limit caps jobs in progress; a rate limit caps starts over a defined time window.
Concurrency 2 therefore does not mean at most two starts per second.

This queue reserves a slot before invoking a job and holds it until the returned promise settles.
With A and B pending, C waits. When A rejects, its slot becomes available and C can start while
B still holds the other slot. Rejection releases capacity just as fulfillment does.

Fast jobs can settle and free slots repeatedly within one second, allowing more than two starts.
Held jobs prevent replacements while both slots are occupied; that says nothing about a general
starts-per-second cap. This queue has no time gate.

The design note supports the slot cap as a way to bound outstanding requests and local resource
use. A rate limit would instead control admission over time, for example to meet an API quota;
that is a general use, not a recorded motive here. Use both when both constraints apply.
