# Bounded queue source packet

Private authoring evidence. Planning only; no public case, rubric, or reference answer here.

Source: https://github.com/sindresorhus/p-limit
Revision: `a8a6fbec4e0e866d6d779b10889bb4f5567e70eb`.
Cache: `/Users/arpit/Developer/workflow/evaluation-sources/p-limit`.
License: MIT, complete notice in `license`; hash recorded in sources.json.
Inspected on 2026-10-14. Implementation and selected test assertions inspected; not executed.

## Source facts

| Evidence | Fact |
|---|---|
| index.js:19-29 | Admission reserves slot; completion releases slot and resumes waiting work. |
| index.js:32-47 | Sync throw/async rejection preserve caller error and still release capacity. |
| index.js:50-63 | Reservation precedes asynchronous function invocation. |
| index.js:70-88 | Default clear drops waiting jobs; opt-in clear rejects their promises. |
| index.js:91-103 | Capacity changes now; queued starts resume in a microtask. |
| index.js:144-147 | Positive integer or Infinity required by upstream validation. |

`test.js:184-194` asserts pending count after clear.
`test.js:199-214` asserts queued AbortError rejections and awaits the active promise.
`test.js:155-181` checks observable active/pending counts.
These are source assertions, not execution receipts.

## Proposed narrow problem

A batch-processing service admits asynchronous jobs up to a finite capacity. Callers await each
admitted result. An operator may clear waiting jobs during a restart, then admit more jobs.
Specify predictable settlement, capacity accounting, and clearing boundaries so callers cannot
wait forever on removed work. Produce one proposed code-adjacent Spec and its index; stop there.
No implementation, benchmark, runtime proof, or upstream implementation access is required.

## Adaptations to disclose privately

- Choose always-reject clearing; omit the upstream unresolved-promise default.
- Restrict capacity to positive finite integers; omit Infinity.
- Define reserved-but-not-yet-invoked work as active if preserving source admission semantics.
- Keep clear reusable. Terminal shutdown or active cancellation would be additional requirements.
- Specify FIFO/fairness only if supported by the public contract, not from this seed alone.

## Contract traps to resolve publicly

1. A reserved slot is active before the function is invoked; clear must name its exact boundary.
2. A rejected active job must preserve its error and free capacity exactly once.
3. Cleared waiting jobs must never execute and each caller must settle once.
4. Lowering capacity may leave more active jobs than the new limit until completions drain them.
5. New submissions after clear need a stated behavior; upstream permits continued use.

Queue state and promise lifetime distinguish this case from the existing immutable routing case.
The public packet must omit upstream identity, code, links, paths, and private source terminology.
Judge verifiability and lifetime correctness. Performance applies only to an explicit work budget;
Root cause applies only to an incident/repair task. Calibration remains case author work.
