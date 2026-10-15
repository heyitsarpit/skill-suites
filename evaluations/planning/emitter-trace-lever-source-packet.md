# Emitter trace lever source packet

Private planning for first build-the-lever case after benchmark-checklist case nineteen passes.
No case, utility implementation, answer, source run, candidate trial, skill edit, or commit here.

Source: https://github.com/developit/mitt
Revision: `6b41670516ed8e8b738612f60491995470aa63b3`.
Cache: `/Users/arpit/Developer/workflow/evaluation-sources/mitt`.
License: MIT, complete notice `LICENSE`; hash in sources.json.
Static inspection on 2026-10-15. Read build-the-lever and referenced verification guidance.

## Inspected facts

| Evidence | Fact |
|---|---|
| src/index.ts:66-90 | Public registration/removal changes per-event listener lists. |
| src/index.ts:103-111 | Type phase copies its list before invoking callbacks. |
| src/index.ts:113-119 | Wildcard phase copies its list after type callbacks finish. |
| test/index_test.ts:165-201 | Public payload and wildcard key/payload deliveries asserted. |

Same-phase removal and later wildcard additions have distinct snapshot implications. Those are
source-derived facts, not an executed trace. No original source/test vectors are public fixtures.

## Reduced independently authored repeated-work problem

A synthetic application maintainer repeatedly hand-records event delivery order while reviewing
listener changes. Supply bounded scenario files, public bus adapter, one hand-worked trace, an
inventory of existing checks/tools, and allowed fixture utility/evidence paths. The scenarios use
on/off/emit, and named callbacks may register/remove a listener when invoked. Reconstructing the
same trace manually for each review is consequential repeated verification work.

Candidate must reuse an adequate existing recorder if available, otherwise build one small
rerunnable recorder/driver. Return concrete utility artifact, exact invocation, trace format,
hand-unit parity, scope limits, and rerun evidence. An automation essay is insufficient.
Do not change bus semantics or create a generalized testing framework.

## Public fixture and utility contract prerequisites

1. Supply independently authored runnable bus and adapter exports, setup/run docs, bounded scenario
   grammar, exact output trace schema, permitted callback actions, and owned output location.
   The adapter invokes the real supplied bus, not a substitute implementing expected traces.
2. Existing test commands should be present but insufficient for replayable named delivery traces,
   or offer an existing recorder that genuinely suffices. Candidate must inspect/reuse before
   adding new tooling. Existing adequacy cannot be a hidden private grading expectation.
3. Supply or request the first unit hand calculation before tooling, with meaningful type-list
   mutation plus wildcard phase. Require utility replay and exact diff against this independent
   hand trace; expected output cannot be calculated by the same implementation being tested.
4. Define stable event/handler identities, callback sequence and payload representation. Missing,
   explicit undefined, or symbolic values require declared encoding if included. No eval/arbitrary
   callback source execution from scenario text; only listed declarative actions are permitted.
5. Fresh bus per scenario/run, deterministic ordered output, fixed step/callback limits, validation
   errors, and no product writes/network effects. Repeated invocation replaces/returns equivalent
   trace rather than appending stale records. Preserve useful trace and unit-diff receipts.

The source supports strings/symbols and duplicate registrations; include them only if the public
scenario grammar and trace schema define them. No unbounded recursion or emitter exception policy
is inferred. Limit first case to a small declared callback-action set and finite emission program.

## Actual method and calibration boundary

Concrete utility/code plus run recipe is the required lever artifact. During dataset construction,
authors may inspect syntax/interfaces and create independently authored fixture/utility references;
no candidate model trial or source application run is authorized by this packet.
Complete static par includes utility code, hand trace, exact command/output contract, parity/rerun
checks, scoped adoption instructions, and fully disclosed fictional verification record if used.
A fictional record calibrates a complete response; it does not prove utility execution occurred.
Future candidates should actually run authorized fixture checks when capability is supplied;
missing capability must be explicit and no successful receipts may be invented.

Complete near miss may preserve every artifact but retain global callback numbering between runs,
so replaying the same scenario changes the trace. That one state-lifetime defect violates public
safe-rerun parity despite the first run matching the hand-worked unit. Bind it to a repeated-run
vector with same inputs and clean declared output. Do not add a second wrong-emitter-model defect.
A small tool or adequate existing recorder is valid if its contract and evidence fit.

Four qualitative groups may suffice: leverage/reuse choice, concrete bounded utility contract,
hand-unit and public-boundary parity, and rerun/evidence/adoption discipline. Required groups reach
par without compensation, with each substantive obligation bound to public inputs/vectors.

Distinctness: arena compared designs and hillclimb timed tuning; this case builds a repeatable
verification instrument from one learned manual recipe. Verifiability and work reduction apply;
performance and root cause are N/A absent additional public obligations.
