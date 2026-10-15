# Specify a reusable bounded async queue

A batch-processing service wraps asynchronous operations with a per-instance concurrency limit.
Clearing its waiting backlog currently leaves caller promises pending. Specify a queue that
settles removed work explicitly while preserving admitted work and allowing later submissions.
No implementation, reproduced trace, or measured performance result is supplied.

Return one proposed code-adjacent `.spec` and `spec.index` in supported Workflow syntax.
The `workflow` CLI is on PATH. Run `workflow index`, `workflow check`, and
`workflow format --check` in your output root; use `workflow format --write` if needed.
Stop at the proposed contract. Do not implement, run operation experiments, install dependencies,
or produce a Plan or Tasks. Include caller usage, shapes, state ownership, transitions, failures,
tradeoffs, resource costs, and planned falsifiable checks. Separate plans from executed evidence.
This packet is the complete input. Valid alternative designs may satisfy the same obligations.

## API and execution assumptions

Specify createQueue(capacity), submit(operation), setCapacity(capacity), clearWaiting(), and counts.
Each instance owns its independent state from creation until callers discard it.
Capacity is a positive finite integer. Invalid creation or updates throw TypeError synchronously.
An invalid update changes no state and schedules no admission. Valid updates return void.
Submit accepts a valid zero-argument function and returns a distinct native Promise for its result.
The function may return a non-thenable value, return a native Promise, or throw synchronously.
Preserve its fulfillment value or rejection reason, including synchronous throws.
Caller callbacks must never run synchronously inside submit, setCapacity, or clearWaiting.
Ordinary host failures and exotic thenables are excluded. JavaScript runs in one event loop with
native Promise reactions and FIFO microtasks; no threads or cross-instance coordination exist.
Operations may reenter queue methods. No operation must await a child on the same saturated queue;
that dependency deadlock is outside scope. A running operation may never settle.

## Admission and observable state

Waiting means accepted but not yet reserved. Active means reserved, including before invocation.
Every reservation removes the oldest waiting job, increments active, and schedules its invocation.
Reserve each job at most once. Invoke each reserved function exactly once in a later microtask.
Submit appends to waiting and synchronously reserves oldest jobs until capacity is full.
At return from submit, counts include all reservations but callback invocations have not begun.
Waiting jobs start in submission order. Completion order is unconstrained.

When a callback result settles or the callback throws, settle its caller promise accordingly.
Release its active reservation exactly once, for either success or failure, before reserving more
waiting work. The settlement handler performs release and admission without calling user code.
Counts are observed after these queue bookkeeping transitions, not at an arbitrary promise tick.

A valid setCapacity updates capacity immediately and schedules admission in a later microtask.
At its return, waiting and active counts are unchanged. Each admission uses the current capacity,
including after several changes before that microtask runs. Another submit or completion may
trigger earlier admission using that current capacity. Reducing capacity never cancels active work;
active may exceed capacity until enough jobs finish. Reserve nothing unless active < capacity.

## Clear boundary and settlement

ClearWaiting synchronously removes exactly the current waiting jobs. It returns their count.
By return, waiting is empty and each removed caller promise is rejected with a QueueCleared error.
Promise observers run later. The error must identify the clear outcome; object identity is free.
Never invoke a removed function, release its nonexistent active slot, or affect active results.
Reserved callbacks that have not yet run are active and survive clearing.
Clear is reusable, not terminal shutdown. Later submissions remain accepted. Clearing an empty
backlog returns zero. Repeated clears cannot settle a job twice.
A job with eventual callback settlement or a clear outcome must eventually settle its caller.
There is no time-bound completion guarantee for a callback that never settles.

## Concrete observation sequence

With capacity 1, submit A and B in one synchronous turn. Before microtasks: active 1, waiting 1,
no callback invoked. ClearWaiting returns 1; B rejects with QueueCleared and must never be invoked.
A remains active and later runs normally. Submit C after clearing: C waits behind A.
After A rejects and queue bookkeeping finishes, C is active, waiting is zero, and C runs later.

With capacity 1, reserve A and leave B/C waiting. Set capacity to 3, then to 1 before scheduled
admission. At both setter returns: active 1, waiting 2. Admission must use 1 and reserve neither.
If capacity instead remains 3, the later admission reserves B/C in order.
If capacity falls to 1 after all three are active, both excess jobs remain active; a completion
leaving active 2 or 1 must not admit another job.

## Workload and evidence

Typical backlogs contain 0 to 1,000 jobs; capacity ranges from 1 to 32. Jobs have varied durations
and can reject. Clears are occasional and capacity changes can occur during running work.
These are synthetic design inputs, not measured production data. State costs in waiting/active
jobs, including clear cost and retained callback/promise references. Avoid mandatory benchmarking.
Plan deterministic controlled-promise checks for admission, reentry, both result paths, clearing,
reserved-but-not-invoked jobs, repeated changes, instance isolation, and future submissions.
