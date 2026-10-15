# Overview

This importer limits reserved work to `capacity` in one process. `makeSlots(1)`
allows one ticket to own a slot; another ticket waits until that owner settles.
`active` counts reserved tickets, including the brief period before invocation.
It is not a count of currently executing JavaScript stack frames.

This is a source-derived explanation and prediction. I did not execute the probes.
No supplied Spec or runtime transcript establishes a different contract.

# Key Concepts

- A ticket combines `work` with the caller promise's `accept` and `decline` callbacks.
- `waiting` owns FIFO tickets not yet reserved; `pending` is its length.
- `reserved` owns active capacity until the admitted task's outcome is known.
- The caller gets a promise for its result; scheduler capacity is separate bookkeeping.

# How It Works

`submit` in `fixture/slots.mjs:25` creates a caller promise and appends its ticket.
It calls `admit` synchronously. `admit` at line 6 removes the oldest ticket and
increments `reserved` at line 9 before queuing a microtask at line 10.
Therefore submitting A already reports active 1, pending 0 while `entered` is empty.
Submitting B in the same turn appends B, but the capacity check refuses to reserve it:
active remains 1, pending becomes 1. The A microtask has not run yet.

The microtask invokes `ticket.work()` at line 12. A records its invocation and returns
its gate promise. `await` waits for that promise's settlement; returning the promise
finishes the reservation lifetime. A releases its slot when its function returns,
so B can already be invoked while A's promise is held.

Rejecting A's gate sends `missing-page` into the catch at line 13. `decline` rejects
the original caller promise with that error. The finally at line 15 releases A once
and calls `admit`. B is dequeued and reserved, then invoked by another microtask.
At the B-held checkpoint active is 1, pending is 0 and entries are A then B.
Fulfilling B with `bravo` sends that value to its caller and releases its reservation.
The final counters are both zero.

C's synchronous `bad-header` throw occurs inside the same try. Catch rejects C's
caller; finally releases capacity and admits D. D returns `delta`; `await` resumes
with that value and the success path accepts D's caller before releasing capacity.
Neither failure type stops later queued work. Each ticket is invoked once.
The scheduler performs accept/decline and finally in its continuation; it does not
wait for arbitrary caller `.then` handlers before releasing or admitting another task.
The final probe waits for both caller outcomes and sees the completed bookkeeping.

From `fixture/`, the two future commands are:

```sh
node probe.mjs held
node probe.mjs throw
```

Predicted checkpoints for `held`:

| label | active | pending | entered | outcomes |
|---|---:|---:|---|---|
| A submitted | 1 | 0 | [] | null |
| B submitted | 1 | 1 | [] | null |
| A held | 1 | 1 | ["A"] | null |
| B held after A failure | 1 | 0 | ["A","B"] | null |
| all settled | 0 | 0 | ["A","B"] | See exact ordered value below |

```json
[{"status":"rejected","error":"missing-page"},
 {"status":"fulfilled","value":"bravo"}]
```

Predicted checkpoints for `throw`:

| label | active | pending | entered | outcomes |
|---|---:|---:|---|---|
| C and D submitted | 1 | 1 | [] | null |
| all settled | 0 | 0 | ["C","D"] | See exact ordered value below |

```json
[{"status":"rejected","error":"bad-header"},
 {"status":"fulfilled","value":"delta"}]
```

The tables supply every printed checkpoint field; their final outcome arrays belong
to the corresponding `all settled` rows. These are predictions from the control flow,
not captured command output. `entered` records invocation, not completion.

# Where Things Live

`fixture/slots.mjs:1` validates and constructs the scheduler. `admit` at line 6 owns
reservation and microtask invocation; its finally owns release and the next admission.
`submit` at line 25 owns ticket creation and the caller promise boundary.
`counts` at line 30 reports reserved and waiting counts.
`fixture/probe.mjs:3` builds gates, line 10 captures counters and invocation entries,
and line 14 translates settled caller results to stable public output.
The held branch starts at line 19; the synchronous-throw branch starts at line 38.

# Gotchas

Capacity is a concurrency limit, not a per-second rate limit. If each job settles
quickly, multiple jobs can start in one second even at capacity 1; there is no clock,
start timestamp or pacing rule in this scheduler. It also does not cancel tasks or
remove waiting tickets. A forever-held task retains its reservation forever, so
later work cannot progress at capacity 1. Progress here assumes settlement and an
advancing event loop. Historical reasons for this implementation are not supplied.
