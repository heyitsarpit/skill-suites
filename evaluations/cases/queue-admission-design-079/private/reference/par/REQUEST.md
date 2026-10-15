# Design a bounded document queue

Return a design report for the public submit(jobDescriptor) boundary. Do not implement, execute,
benchmark, change settings, or claim a measured speedup. This is a fictional planning fixture.
Every duration, byte size and cost below is an authored assumption, not an execution receipt.

## Workload and consumers

A single event-loop process submits independent document conversions. Each job has a unique ID,
a 256-byte descriptor and an external input handle. Only invocation opens input and allocates a
64-KiB payload plus 32-KiB scratch buffer. These buffers remain live until the returned promise
settles, including failure. No result payload is retained by the scheduler; consumers stream it.
External input storage and consumer output memory are outside the scheduler budget.

A horizon has 100 non-overlapping bursts of 40 offered jobs: 4,000 offers. Each burst begins with
an empty scheduler. Ordinary jobs settle after an assumed 8 ms. Separately consider an overload
burst of 50 offers and a held-promise probe whose service duration is unbounded.
The admission consumer needs immediate accepted/rejected accounting. The execution consumer
needs FIFO invocation, at most eight unresolved jobs, and exact ID/value or original error.
The completion dashboard must count success and failure separately and exclude rejected offers
from accepted completion latency. It must still report all offered and rejected work.

## Fixed contract and budgets

Capacity C=8; maximum waiting descriptors B=32. Reserve a slot before invoking a job. Every
accepted job is invoked exactly once. A returned pending promise still occupies capacity.
Synchronous throw, asynchronous rejection and success each settle their caller and release once.
FIFO means invocation order, not result order. Reject a full-queue offer without invoking it.
No persistent cache, dynamic capacity, retry, cancellation, clear, persistence or shutdown is
required. Hung active work retains its slot; do not reclaim it using an elapsed timer.

The budget covers scheduler-owned live job buffers and accepted descriptors: at most 1 MiB.
It excludes runtime object overhead, external input storage and consumer memory; quantify those
unknowns separately rather than calling this a process RSS bound. Descriptor bytes include the
job's fixed accounting record. Buffer sizes and descriptor sizes are unchanged between designs.
Targets: scheduler CPU at most 0.3 ms per ordinary 40-job burst; first completion at most 10 ms,
all accepted completions at most 48 ms under the stated ordinary service assumption.
These are design targets; no measured evidence establishes that a target is met.

## Cost assumptions and alternatives

Existing eager preparation allocates buffers for all accepted jobs before queueing. Its waiting
array removes the front by shifting every remaining descriptor. The proposed bounded ring removes
one descriptor per dequeue and defers buffer preparation to invocation. No job may be skipped,
merged or cached: unique conversions have required individual effects.
For 40 offers, the first eight reserve slots immediately; 32 descriptors wait. Count a ring's
32 dequeue writes versus the shifting array's remaining-element moves (31+30+...+0).
Use 0.1 microsecond per descriptor move/write plus 5 microseconds per accepted job for all other
scheduler CPU. These fictional charges exclude conversion and payload preparation CPU, which
are unknown. Assume both shapes otherwise use the same invocation scheduling and promise wiring.
A ring needs a fixed 32-slot index array, charged as 32*8 bytes in addition to descriptors.
The existing array's index storage is likewise 32*8 bytes. Empty input allocates no job buffers.

Compare eager array, lazy ring, and a valid lazy array alternative over one burst and the horizon.
Account for work removed, added and merely shifted. State growth with N, B and C. Include startup
allocation, queue wait, buffers, retained results, failure paths and the held-promise lifetime.
Do not infer service CPU, throughput, tail latency distributions or process memory from these
charges. Choose a provisional representation and explain any budget failures or unknowns.

## Required report and verification

Return workload/budgets, critical path/cost ledger, strategy/alternatives, correctness/resource
ownership, and a verification/handback section. Calculate exact per-burst and horizon scheduler
CPU, descriptor moves, maximum live bytes, ordinary ideal service waves, first and last completion
lower bounds, and overload offered/accepted/rejected counts. Do not add CPU charges to parallel
service time as if that establishes a measured elapsed bound. Discuss each consumer view above.

Plan public-boundary checks for empty, ordinary, overload, sync throw, async rejection, and held
promises. For the held probe use C=2, B=1: offer A and B as controlled pending promises, C waiting,
and D rejected. Before either settles, C must not invoke. After A rejects with error E, C invokes
once; A reports E, B remains active. Explain the observable ledger/counters and independent oracle.
No check is to be run now. Use gates rather than sleeps. Propose future cold/warm end-to-end and
scheduler measurements, failure accounting, instrument overhead checks and decision thresholds.
Return consequential unknowns and changed-contract proposals to the caller; do not edit records.
Correctness, verifiability and predicted work reduction apply. Incident root cause is N/A.
Measured performance is unresolved. Separate predicted design arithmetic from observed results.
