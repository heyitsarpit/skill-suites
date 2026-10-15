# Emitter Task decomposition source packet

Private planning for first to-task case after composition case seven passes. Not an approved case.
No Plan/Spec fixture, Task answer, source execution, trial, skill edit, or commit is authored here.

Source: https://github.com/developit/mitt
Revision: `6b41670516ed8e8b738612f60491995470aa63b3`.
Cache: `/Users/arpit/Developer/workflow/evaluation-sources/mitt`.
License: MIT, complete notice `LICENSE`; hash in sources.json.
Static inspection on 2026-10-14. Read to-task, workflow-cli, writing, design-for-verification.

## Inspected facts

| Evidence | Fact |
|---|---|
| src/index.ts:1-9 | String/symbol event keys; wildcard receives key and payload. |
| src/index.ts:23-38 | Key-specific overloads and optional-payload emit overload. |
| src/index.ts:103-119 | Type listeners run before wildcard listeners in separate snapshots. |
| test/test-types-compilation.ts:63-77 | Wrong payloads fail; optional event permits omission. |
| test/index_test.ts:92-98 | Symbol event registration is asserted. |
| package.json:scripts | test-types, typecheck, mocha, and combined test commands exist. |

Source assertions and command declarations were inspected, not executed or proven available in
an adapted fixture. Wildcard typing uses unions; it does not preserve key/payload correlation as a
single discriminated record. Introducing such a record is an adaptation, not a source guarantee.

## Proposed independently authored fixture input

A document workspace is adding a typed audit listener to its existing in-process event service.
Public input should contain a small synthetic repository snapshot, active Epic, agreed Plan,
settled Spec, existing Task records, bounded write paths, and working tool/check declarations.
All fixture text/code is independently authored. Private provenance labels the snapshot synthetic
and ties its runtime/type obligations to inspected source facts; no fabricated historical receipts.

Suggested settled obligations: existing key-specific subscriptions and payload optionality remain;
audit delivery receives one shared discriminated EventRecord; ordinary listeners precede audit;
symbol event keys remain supported; existing exports/callers remain compatible.
Suggested open question: listener registration during an emission may join the audit phase or
wait until the next emission. Keep only this mutation extension unresolved, not baseline delivery.
The authored Spec must make baseline fixed-listener behavior complete and separate the extension.

## Actual method-fit result

Produce/revise supported workflow Task artifacts, with bounded complete behavior slices,
description steps paired with checks, observable acceptance, Plan derives_from/satisfies links,
real blocked_by edges, statuses, preserved IDs/unrelated work, next Task, and parallel frontier.
Do not implement emitter code, redesign unsettled contracts, or return a generic procedure essay.
No Spec output is required. Candidate artifact checks are distinct from implementing product tests.

## Construction decisions and prerequisite limits

1. Give supplied Plan outcomes/decisions/questions stable references. Task acceptance derives from
   them; author must not infer audit semantics from upstream or invent the mutation answer.
2. Include one existing applicable Task to reuse and one unrelated record to preserve. Explicitly
   declare which existing task is done and which actual shared protocol prerequisite remains.
3. First slice should deliver a complete typed emit-to-audit path with its checks, not isolated
   types-only then runtime-only layers. Other event-family paths may be independent where their
   interfaces and write paths do not conflict; record shared-path conflicts without false blockers.
4. Keep the mutation extension draft until its real design question is settled. If settled baseline
   work needs a shared EventRecord contract, include that agreed contract in the Spec input;
   do not create a draft dependency that needlessly blocks the baseline tracer bullet.
5. Supply actual fixture-local type/runtime checks and workflow tooling, or explicit unavailable
   prerequisites. Upstream scripts inform check categories only; copy no commands blindly.
   Acceptance must cover wrong-payload rejection, optional payload, audit order, and symbol keys
   only in the slices that own them. No implementation/test execution is required by this request.

## Calibration planning

Complete par must preserve existing work, cover every in-scope Plan outcome, distinguish genuine
prerequisites from grouping, keep the open mutation extension draft, and show a justified frontier.
Complete near miss should differ in one consequential graph decision: mark that extension open
and ready despite its unresolved Spec question. Keep all other Task text, links, and edges sound.
Alternative independent slice graphs are valid if each has complete acceptance and correct edges.
Private grading must trace each dependency/readiness expectation to supplied public obligations.
Future author/checker should structurally validate complete Task fixtures and inspect readiness;
planned commands, source script text, and static checks are not candidate execution receipts.

Distinctness: this case records delivery work from settled inputs and one scoped design blocker;
it does not ask for contracts, emitter implementation, or composition architecture.
Verifiability applies. Performance, root cause, and work reduction are N/A absent added obligations.
