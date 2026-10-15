# Provisional lazy ring design

## 1. Workload, assumptions and source boundary

This is a static design from a fictional fixture. The horizon is 100 empty-to-empty bursts of 40
offers, or 4,000 distinct conversions. Ordinary service is assumed to be 8 ms. Capacity is C=8,
the waiting bound is B=32, and the specified scheduler-owned live-byte budget is 1 MiB. The three
consumers need immediate admission counts; FIFO invocation with at most eight unresolved jobs and
original ID/value or error; and separate success, failure, accepted-latency and offered/rejected
dashboard counts. No conversion is skipped, merged or cached.

The p-limit excerpt increments its active count before dequeuing and starting queued work. Its run
path invokes the function, resolves the caller with the resulting promise, awaits that promise
through success or rejection, then decrements the active count and resumes the next waiter. The
excerpt also exposes active and pending counts. Those are source observations. The finite waiting
bound, document identities, buffers, costs, consumers and contract in this report are fictional
adaptations; the excerpt does not establish the imported queue's storage or cost. No upstream
defect or measured performance is asserted.

## 2. Critical path and cost ledger

The path is offer -> bounded admission and reservation -> FIFO invocation and preparation ->
conversion settlement -> publish the original outcome and release once -> start the next waiter.
Queue wait precedes invocation. Reservation includes scheduled work not yet invoked. A caller may
receive the conversion promise before settlement, but that does not release the scheduler slot.
Successful and failed service, input opening and preparation CPU remain unknown.

For a 40-offer burst all offers fit the combined active and waiting bounds. The array baseline
performs 32 enqueue-index writes for its 32 waiting descriptors. Draining the waiting array shifts
31+30+...+0=496 descriptors, for 528 counted queue operations. A ring performs 32 enqueue and
32 dequeue index writes, or 64 operations. Common scheduler CPU is 40*5=200 microseconds. The
baseline and a lazy shifting array both cost 200+528*0.1=252.8 microseconds, or 0.2528 ms, per
burst. The ring costs 200+64*0.1=206.4 microseconds, or 0.2064 ms, per burst. Both are below the
fictional 0.3-ms scheduler CPU target under these charges.

Across 100 bursts, the array shifts 49,600 descriptors and writes 3,200 enqueue indices, for 52,800
operations and 25.28 ms. The ring writes 6,400 indices and costs 20.64 ms. The predicted difference
is 4.64 ms over the horizon: 464 fewer operations, or 46.4 microseconds, per burst. These are
planning calculations, not measurements. The model does not price conversion, input or
payload-preparation CPU.

Each job's payload and scratch buffers total 96 KiB; its descriptor is 256 bytes. The eager
baseline's peak specified storage is 40*96 KiB + 40*256 bytes + 32*8 bytes = 3,942,656 bytes,
which exceeds 1,048,576 bytes. A lazy design with eight invoked jobs retains eight buffer pairs,
all 40 accepted descriptors and the 32-slot index array: 8*96 KiB + 40*256 bytes + 32*8 bytes
= 796,928 bytes. That leaves 251,648 bytes in the specified budget. Runtime overhead, external
input and consumer memory remain outside this calculation. Scheduler result-payload retention is
zero. Empty input has no job buffers; the stated fixed index allocation is 256 bytes at startup.
Buffers remain live until actual settlement on both success and failure.

With 40 ordinary jobs and eight slots, ideal service occupies five waves. First completion is
bounded below by 8 ms and the last by 40 ms under the assumed service time; the last wave waits
32 ms before service. These service-only lower bounds fit the 10/48-ms targets but do not prove
them. Unknown scheduler delays, input skew, preparation and runtime pauses remain. Do not add
parallel service time to aggregate scheduler CPU as an elapsed-time proof.

For accepted N, admission and common scheduling are O(N). A ring has O(N) queue work and O(B)
index storage. A shifting array can perform O(N*B) queue moves in the general bounded case; with
fixed B its work is linear in N, while allowing B to grow with N can make it quadratic. Specified
buffers are O(C), retained accepted descriptors are O(C+B), and horizon charges add over bursts.
The charge model says nothing about service distributions or tail latency.

## 3. Strategy and alternatives

Use a lazy ring provisionally. It meets the fictional specified live-byte and scheduler-charge
targets, with fewer counted queue operations than a shifting array. Eager preparation fails the
specified buffer budget. A lazy shifting array also meets that byte budget and the scheduler CPU
target under the given charges; it is simpler, so it remains a valid choice if the predicted
46.4-microsecond difference per burst does not justify ring bookkeeping. Deferring preparation
changes when work occurs, not the number of buffers or the total preparation work. No timing
winner is established. If C, B, buffer sizes or service mix change, recalculate before adopting a
representation.

## 4. Correctness and resource ownership

The scheduler owns accepted descriptors, reservations and active/waiting counts. It reserves a
slot before invocation, starts jobs in FIFO order, and rejects a full offer without invoking it.
Success, synchronous throw and asynchronous rejection each publish the original ID and outcome,
release buffers and the slot once after settlement, then permit the next waiter to start. Promise
adoption for the caller does not end the underlying operation. A held promise keeps its slot and
buffers; no timeout reclaims them. A permanently held job can stall progress. Eventual drain
assumes invoked work settles and the event loop runs.

The overload burst offers 50 jobs: at most 40 can be accepted with C=8 and B=32, and the rest are
rejected without invocation. The admission view reports every offer and immediate decision. The
execution view reports FIFO starts and unresolved work. The dashboard's accepted completion
latency excludes rejected jobs, while offered and rejected totals stay visible and success plus
failure accounts for every accepted completion. No process-RSS guarantee follows from the
specified buffer bound.

## 5. Verification and caller handback

No implementation, test, benchmark, candidate or source workload has run. All arithmetic above
comes from authored assumptions. Measured performance is unresolved.

At the public boundary, an empty input produces no invocation or job buffers. An ordinary burst
accepts, invokes and settles every job once, starts FIFO, stays within C/B and returns independent
oracle values by original ID. An overload burst reports every offer, rejects excess work without
invoking it, and keeps dashboard success/failure separate from rejected offers. Synchronous throw
and asynchronous rejection preserve original errors, release once and allow the next waiter to
start.

For C=2, B=1, A and B occupy the active slots, C waits and D is rejected. Before settlement, only
A and B have invoked. When A rejects with E, A reports E, C invokes once and B remains active.
Use explicit settlement gates, not sleeps. The independent oracle is the expected invocation
ledger plus distinct ID/value/error fixtures; count conversion calls and live buffers as well as
returned promise outcomes. Await B and C before claiming a full drain.

Future verification should compare the public submit/conversion/result boundary in cold startup
and warm bursts, keeping ordinary, skewed, overload, held and failure classes separate. Measure
scheduler CPU, queue wait, preparation and service independently; report first/all completion,
p50/p95/p99, offers/accepted/invoked/success/failure/rejected, specified live bytes and process
RSS separately. Confirm outputs and completed work, and check instrumentation overhead. Use equal
settings and alternating runs; report median and range. Adopt only with correctness and evidence
meeting the 0.3-ms, 1-MiB and 10/48-ms targets. If variance hides a design difference, retain the
simpler lazy array or report no measurable gain. If evidence is missing or a target fails, return
an unresolved result. Deadline/cancellation, process-RSS, worker-pool or larger-admission
requirements change the contract and belong with the caller for Plan/Spec/Task reconciliation.
