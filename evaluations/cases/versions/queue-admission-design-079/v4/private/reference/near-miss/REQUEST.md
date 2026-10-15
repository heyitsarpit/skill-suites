# Design a bounded document queue

Return a design report for the public `submit(jobDescriptor)` boundary. Do not implement, execute,
benchmark, change settings, or claim a measured speedup. This is a fictional planning fixture.
Every workload, duration, byte size, budget and cost below is an authored assumption, not a
measurement or execution receipt.

## Source excerpt and adaptation boundary

Use the supplied p-limit excerpt at `public/source/p-limit-index.js` as a narrow source reference.
It is from `index.js` lines 19-89 at the pinned revision identified in `NOTICE.txt`. The excerpt
shows selected scheduling and promise-settlement code. It does not establish the storage,
capacity, complexity or cost of the imported queue implementation.

The queue requirements, admission bound, job descriptors, payloads, consumers and all numeric
workload/cost values below are independent fictional adaptations. Do not describe them as
p-limit behavior, and do not claim an upstream defect or measured performance result. Separate
source observations from design choices you introduce for this scenario.

## Workload and consumers

A single event-loop process submits independent document conversions. Each job has a unique ID,
a 256-byte descriptor and an external input handle. Processing a job opens its input and allocates
a 64-KiB payload plus a 32-KiB scratch buffer. These buffers remain live until the returned promise
settles, including failure. No result payload is retained by the scheduler; consumers stream it.
External input storage and consumer output memory are outside the scheduler budget.

A horizon has 100 non-overlapping bursts of 40 offered jobs, or 4,000 offers total. Each burst
begins with an empty scheduler. Ordinary jobs settle after an assumed 8 ms. Separately consider
an overload burst of 50 offers and a held-promise probe whose service duration is unbounded.
The admission consumer needs immediate accepted/rejected accounting. The execution consumer
needs FIFO invocation, at most eight unresolved jobs, and the exact ID/value or original error.
The completion dashboard must count success and failure separately and exclude rejected offers
from accepted completion latency. It must still report all offered and rejected work.

## Fixed contract and budgets

Capacity C=8; maximum waiting descriptors B=32. Reserve a slot before invoking a job. Every
accepted job is invoked exactly once. A returned pending promise still occupies capacity.
Synchronous throw, asynchronous rejection and success each settle their caller and release once.
FIFO means invocation order, not result order. Reject a full-queue offer without invoking it.
No persistent cache, dynamic capacity, retry, cancellation, clear, persistence or shutdown is
required. Hung active work retains its slot; do not reclaim it using an elapsed timer.

The budget covers scheduler-owned live job buffers and accepted descriptors: at most 1 MiB. It
excludes runtime object overhead, external input storage and consumer memory; quantify those
unknowns separately rather than calling this a process RSS bound. Descriptor bytes include the
job's fixed accounting record. Buffer sizes and descriptor sizes are unchanged between designs.
Targets: scheduler CPU at most 0.3 ms per ordinary 40-job burst; first completion at most 10 ms,
all accepted completions at most 48 ms under the stated ordinary service assumption. These are
design targets; no measured evidence establishes that a target is met.

## Baseline and cost assumptions

The fictional existing design prepares all accepted jobs before placing them in its waiting array.
That array removes its first descriptor by shifting the remaining descriptors. This is a scenario
baseline, not a claim about p-limit. Consider at least one contract-valid alternative and explain
its admission, preparation and FIFO behavior. You may compare additional alternatives.

Use these authored charges when estimating scheduler work: 0.1 microsecond per descriptor move
or queue-index write, plus 5 microseconds per accepted job for all other scheduler CPU. These
fictional charges exclude conversion and payload-preparation CPU, which are unknown. Assume
compared designs otherwise use the same invocation scheduling and promise wiring. If a design
uses a fixed 32-slot index array, its assumed storage charge is 32*8 bytes; the baseline waiting
array's index storage has the same charge. Empty input allocates no job buffers.
Count each waiting-descriptor enqueue as one queue-index write and each shifted descriptor
as one move.

For one burst and the horizon, calculate the work and specified live bytes implied by the model.
State growth with N, B and C. Account for startup allocation, queue wait, buffers, retained
results, failure paths and held-promise lifetime. Do not infer service CPU, throughput, tail
latency distributions or process memory from these charges. Choose a provisional representation
and explain any budget failures or unresolved unknowns.

## Required report and verification

Return workload/budgets, source facts and adaptation boundary, critical path/cost ledger, strategy
and alternatives, correctness/resource ownership, and verification/handback. Calculate exact
per-burst and horizon scheduler CPU, descriptor moves or writes, maximum live bytes, ordinary
ideal service waves, first and last completion lower bounds, and overload offered/accepted/
rejected counts. Keep scheduler CPU separate from parallel service time; CPU charges do not prove
an elapsed bound. Discuss each consumer view above.

Plan public-boundary checks for empty, ordinary, overload, sync throw, async rejection and held
promises. For the held probe use C=2, B=1: offer A and B as controlled pending promises, C waiting,
and D rejected. Before either settles, C must not invoke. After A rejects with error E, C invokes
once; A reports E, B remains active. Explain the observable ledger/counters and independent oracle.
Do not run checks now. Use gates rather than sleeps. Propose future cold/warm end-to-end and
scheduler measurements, failure accounting, instrument-overhead checks and decision thresholds.
Return consequential unknowns and changed-contract proposals to the caller; do not edit records.
Correctness, verifiability and predicted work reduction apply. Incident root cause is N/A.
Measured performance is unresolved. Separate predicted design arithmetic from observed results.
