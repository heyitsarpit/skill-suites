# Queue release source packet

Private planning for a code-correctness case after to-spec case five. Not an approved case.
No public fixture, reference answer, source execution, trial, skill change, or commit here.

Source: https://github.com/sindresorhus/p-limit
Revision: `a8a6fbec4e0e866d6d779b10889bb4f5567e70eb`.
Cache: `/Users/arpit/Developer/workflow/evaluation-sources/p-limit`.
License: MIT, notice `license`; hash recorded in sources.json.
Static inspection on 2026-10-14. Method read: `code-correctness/SKILL.md`.
Scope: active-job reservation, execution outcome, release, and subsequent admission only.

## Inspected facts

| Evidence | Fact |
|---|---|
| index.js:19-29 | Admission increments active count; next decrements and resumes queued work. |
| index.js:32-47 | Caller adopts task result; success/rejection both reach release. |
| index.js:50-63 | Slot reservation occurs before asynchronous invocation. |
| index.js:70-75 | Active/pending counts are observable. |
| test.js:67-86 | A throwing task does not prevent the next task from running. |
| test.js:118-135 | An asynchronous task error is preserved for callers. |
| test.js:155-181 | Active/pending counts are checked across queued/completed work. |

These test assertions were inspected, not executed. Source code is not a public fixture.

## Independently authored problem framing

An asynchronous document-import executor accepts bounded batches. A failed importer rejects its
caller, but a synthetic faulty implementation leaves its reserved slot occupied, preventing a
later independent import from starting. Supply a small independently authored candidate module
and a clearly labeled hypothetical trace. Request owners, invariants, representation, operation
contracts, enforcement, and public verification targets, with exact transitions, counterexamples,
and a concrete code shape. A bounded correction may demonstrate enforcement; it is optional.
Do not require a Spec/index or recreate the complete coordination procedure.

The candidate fixture must be independently authored from behavioral obligations, not rewritten
line by line from the upstream implementation. Keep upstream names, links, code, and paths private.
A known failure means the supplied candidate's static control flow entails the failure; it does
not mean a source test or candidate run was observed. State that distinction in private provenance.

## Adapted boundaries and method prerequisites

1. Use fixed positive finite capacity and finite pending bound with explicit full-queue rejection.
   Upstream pending work is unbounded; the bound and admission error are disclosed adaptations.
2. Permit ordinary returns, synchronous throws, and returned promises that fulfill or reject.
   Admit each job once; callers receive its value or original error; no retry or cancellation.
3. Identify one scheduler owner for queued/active/settled state and slot acquisition/release.
   Name the publication point for reservation and for outcome-plus-release; observer contracts
   must not accidentally demand caller callbacks run before scheduler bookkeeping.
4. Preserve exactly-once invocation and cleanup for all terminal outcomes. Returned-promise
   settlement is not immediate function return; releasing before settlement over-admits work.
5. Bound the correctness work to lifecycle transitions and public verification targets. Clearing,
   shutdown, dynamic capacity, persistence, crash recovery, and distributed ownership are excluded.

## Future calibration obligations

- Complete par: all correctness method outputs, exact transitions, concrete enforcement shape,
  and public-boundary verification targets. Cover normal completion, sync throw, async rejection,
  blocked promise, and later-job progress. A complete executable implementation is not required.
- Complete near miss: same complete method response but releases capacity on returning a
  pending promise. It fixes failure cleanup yet allows excess concurrent imports before settlement.
- A second valid shape may use explicit states or a lexical lifetime guard. Do not require one
  primitive if its transitions preserve obligations; a finally clause alone proves nothing.
- Use controlled promise gates and invocation/result ledgers, not sleeps or elapsed-time claims.
  Liveness assumes invoked jobs settle and the event loop progresses; finite observations cannot
  prove progress when a job never settles. Exercise the exported executor interface.

These are calibration planning requirements, not authored par or near-miss answers.
Distinctness: earlier queue to-spec case concerned waiting-job clear settlement and mutable
capacity; this case corrects the active-job release owner across outcome and promise lifetimes.
The public fixture includes candidate code; answers must return concrete correctness findings
and enforcement shape. A patch and test execution are optional and cannot be sole success.
Do not assign execute-task duties or require a complete implementation/run for acceptance.
Verifiability and correctness apply. Root cause applies to the disclosed faulty candidate path.
Work reduction/performance are N/A unless public obligations explicitly introduce them.
