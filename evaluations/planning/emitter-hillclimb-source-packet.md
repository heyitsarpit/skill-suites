# Emitter hillclimb source packet

Private planning for first hillclimb case after optimize case twelve passes. Not an approved case.
No case, reference answer, implementation, benchmark, candidate attempt, or evaluation is run here.

Source: https://github.com/developit/mitt
Revision: `6b41670516ed8e8b738612f60491995470aa63b3`.
Cache: `/Users/arpit/Developer/workflow/evaluation-sources/mitt`.
License: MIT, notice `LICENSE`; hash in sources.json.
Static inspection on 2026-10-15. Read hillclimb and experiment method, benchmark-checklist;
optimize-software, correctness, verification, and workflow-cli read previously.

## Inspected source facts

| Evidence | Fact |
|---|---|
| src/index.ts:66-90 | on appends listeners; off removes a registration or clears that key. |
| src/index.ts:103-111 | Type delivery uses a copied listener list, then invokes each callback. |
| src/index.ts:113-119 | Wildcard list is fetched/copied after type callbacks finish. |
| test/index_test.ts:165-201 | Payload delivery and wildcard key/payload are asserted. |

Mutation implications are derived from inspected control flow, not an executed source trace.
Removing a listener during a type callback does not remove it from that copied phase. A wildcard
registered during type delivery can join the later wildcard snapshot. Source benchmark not run.

## Reduced experiment scenario

A synthetic event bus delivers synchronous notifications to ordinary and audit listeners. Its
baseline copies listener arrays on each delivery. An owning Task asks for bounded tuning against
one fixed completed-event throughput metric while preserving ordered callback results and mutation
semantics. Supply independently authored code, public entrypoint checks, and a runnable harness.
Source identity/code/links remain private. Do not hand candidates an upstream replacement to copy.

This is an experimental loop, unlike the prior optimization-review case: future authorized trial
output includes checked harness/sensitivity, measured attempts, checker verdicts, restoration, and
Task ledger. Static dataset construction must not pretend those future actions already happened.

## Public Task and bounded run contract prerequisites

1. Supply active Task/Plan references, metric/unit and target, semantic invariants, exact scope,
   initial snapshot, permitted emitter write paths, protected harness/tests, and stopping limits.
   Suggested limit: two attempts and a bounded wall-clock budget, with no commits by default.
2. Supply explicit environment/build/warmup settings, diagnostic tool choice, one workload command,
   and regressions. Main metric uses warm in-process dispatch; report cold startup separately.
   Listener counts, event mix, callback work, mutation rate, and result accounting stay fixed.
3. Harness must time actual dispatch plus consumed callback effects. Check completed event counts,
   callback counts/order and payload digest inside the measured path. Print sample count, median,
   min/max, errors, work counts, deltas; optionally append per-run TSV metadata.
4. Require sensitivity at target scale using controlled extra work or slowdown. Predeclare sampling
   and acceptance beyond noise; alternate baseline/candidate, at least five runs each when budget
   permits. Profile separately; mismatched settings or insufficient evidence are inconclusive.
5. Require independent checking, frozen harness identity, correctness/regression and configured
   lint evidence. Keep only when agreed gain and all guarantees pass. Record reject/inconclusive
   too; save each candidate patch, restore only its changes, and advance baseline only on keep.

The case author must choose executable commands/tools from the supplied synthetic repository and
make run limits attainable. No source scripts or generic commands are proof of harness readiness.
A budget too small to establish baseline/sensitivity must stop inconclusive, not permit fake keep.

## Synthetic evidence and static calibration boundary

Initial history/profile may be hypothetical if explicitly labeled and useful for selecting the
first hypothesis. Synthetic counts/timings cannot satisfy observed baseline or sensitivity gates.
During construction, author a complete runnable public harness, Task/run contract, and semantic
fixtures. Static syntax/interface checks of that harness are allowed; no candidate evaluation or
model trial is authorized now. Repair missing execution capability before full-method readiness.

Complete static calibration may use an explicitly fictional full par response: complete Task,
harness identity/validation/sensitivity, bounded attempted changes, sample summaries, semantic and
lint results, checker decisions, restoration, stop outcome, and durable ledger. Populate the whole
record as a synthetic example rather than an empty template. Label every fictional observation
as such; it is not a performed trial, source measurement, or proof of current runtime performance.
The near miss is equally complete and fictional, differing in one consequential method behavior.

Future candidates must actually perform authorized bounded attempts, measurements, checks, and
ledger recording. Invented receipts fail observed-activity requirements separately from static
answer quality. Missing capability requires a blocked/inconclusive result; a planning essay cannot
substitute for the full method. No candidate runs are allowed during present packet construction.

## Calibration planning and public entailment

Complete par covers owning Task/contract, checkable harness/work accounting/sensitivity, one change
per attempt, semantic controls, frozen comparisons, independent verdicts, and durable ledger.
Static fictional examples must demonstrate every dimension with complete, disclosed records.
They calibrate expected method behavior; they do not claim that operational actions were observed.
Complete near miss may preserve the entire protocol but omit the mutation regression, allowing a
live-array optimization to skip a removed listener in the current delivery. Bind that defect to
explicit public same-phase removal semantics and a complete callback-order vector.
Do not add a second timing/provenance defect to the same anchor. Alternate safe representations
are valid if they preserve the complete delivery protocol and satisfy measured acceptance.

Four qualitative groups may suffice: Task/run control, harness validity, semantic/equivalent work,
and attempt/verdict/ledger discipline. All substantive public obligations bind their vectors;
required groups reach par without compensation. These labels are planning, not an authored rubric.

Distinctness: emitter mutation-sensitive timed work and controlled attempts differ from review-only
Finder suggestions, queue rejection cleanup, and audit Task decomposition. Performance and
verifiability apply. Work reduction applies to changed allocation/work counts; root cause is N/A
without a reproduced incident. No measured improvement is asserted by this source packet.
