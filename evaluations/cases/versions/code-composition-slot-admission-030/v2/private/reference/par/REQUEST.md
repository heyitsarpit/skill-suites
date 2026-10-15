# Queue admission and execution composition

Use code-composition to propose boundaries for the supplied queue sketch. Return a bounded design,
not implementation or a Spec. The scheduler does not yet own admission state; justify the new owner
and establish its correctness contract before composing its public operations.

Requirements:
- One shared queue accepts zero-argument jobs returning a value, promise, or throwing synchronously.
  Limit is fixed at two; at most four jobs wait. A fifth waiting job rejects with QueueFull.
- Admission reserves a slot synchronously before scheduling a job's invocation on a microtask.
  Reserved jobs count as active even before invocation. Waiting jobs use FIFO admission.
- A slot lasts through the adopted result's settlement, including synchronous throw and rejection.
  Returning a promise to the caller is not evidence that the slot remains reserved.
- Each accepted submission returns exactly its job's value or original rejection cause. Never
swallow
  a rejection publicly. No cancellation, resizing, retry, deadlines, shutdown or durable storage.
- The injected microtask scheduler is borrowed, total, asynchronous and eventually invokes each
  callback exactly once. Jobs may reenter submit. Pending jobs do not count as active.
- Callers keep branching and retry policy. An export caller submits upload only after rendering
  succeeds; a thumbnail caller submits once and reports a job failure without retry.
- Keep admission, runtime state, execution, and immutable submission meaning distinct. Describe
  established facts and their enforcement; do not expose raw counters or mutable slot records.
- Return flow, concerns/boundaries, authoritative protocols, each operation's input/result/failure/
  dependencies and state/lifetime obligations, whole-composite closure, two caller sketches,
  correctness handoff, boundary review, proposed public observations and unresolved ownership.
  Explain whether work-as-data adds value here. Do not fabricate executions or speed claims.

Public observations to reason about (checks are proposed, not commands to execute):
1. Hold A's promise open; submit B and C before scheduled callbacks. A/B count active and C waits.
   After A starts and remains unsettled, C must remain uninvoked.
2. Resolve A: C is admitted once, after the slot release. Resolve or reject C: its caller sees the
   matching value or original cause. Repeat with a synchronous throw from A.
3. With A/B held, C/D/E/F wait. G rejects QueueFull without invoking G or changing A-F order.
4. A synchronously submits H while running: H cannot acquire an extra active slot. FIFO is retained
   against older waiting jobs. A returning H's promise can deadlock; explicitly state this limit.

No executable implementation, test command, numeric benchmark or full workflow artifact is required.
