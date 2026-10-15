# Independent static review: PASS

Reviewed at 2026-10-14T20:08:14.633979+00:00.
Case: `build-the-lever-queue-settlement-ledger-023`.
Case SHA-256: `3967cb9c5ac2adb163c6fd2d5667dfd64adddbf9f55d46de71e6c1fefb5609d1`.
Snapshot SHA-256: `641665df682c5d81a93a2962f64ef62aa7c73697adaca79ae9021d03b789c77d`.
Exact packet identity independently verified against the external snapshot.

## Scope and receipts

Read skills/AGENTS.md, evaluations/docs/authoring.md, evaluations/BUILD.md,
build-the-lever, design-for-verification and its runtime-verification reference.
Read every public artifact, both complete anchors, rubric, vectors, provenance and license.
Only this independent-review.md/json pair was written.
No workload, fixture, source, lever, harness, candidate, model trial or benchmark was executed.
Static PASS is readiness/calibration evidence, not runtime success.

Read-only check-packet returned PASS for exact inventory, aggregate, all byte hashes and both
REQUEST copies. All nine JavaScript files passed node --check; all JSON parsed.
Current entrypoint, dependency, AGENTS and authoring hashes match snapshot method bindings.
Baseline hashes independently match every protected fixture/oracle file.
The complete recursive anchor diff changes one expression in tools/ledger.mjs only.

## Source facts and adaptation

Local evaluation-sources/p-limit HEAD independently equals
`a8a6fbec4e0e866d6d779b10889bb4f5567e70eb`.
index.js SHA-256: `edde12a4a4dbdbe8d27161cdd0853db0bab435d5dc6c15f9f4dedc27ee9bca60`.
license SHA-256: `5c932d88256b4ab958f64a856fa48e8bd1f55bc1d96b8149c65689e0c61789d3`.
Private MIT copy matches source license exactly and retains Sindre Sorhus attribution.
Source run resolves the caller with result, then independently awaits result before next().
Thus caller adoption alone is not its reservation-lifetime proof.
Default clearQueue clears waiting records without settlement; reject mode dequeues/rejects with
AbortSignal.abort().reason. Active work is unaffected. Synthetic clear(), one-slot array queue,
generic AbortError and ten-turn checkpoints are explicitly narrow adaptations.
No source microtask parity, source reproduction, repair or measured performance is claimed.

## Fidelity, solvability and hand oracle

The deliverable is a small retained rerunnable lever, with the first unit hand-derived before
wrapping and compared independently afterward. list is inadequate inventory; drive is adequate
raw observation and correctly reused. ledger drives each scenario once, creates ordered rows and
finished counts, and overwrites only report. verify reads independent hand/full oracles and hashes;
assert failures exit nonzero. Fresh-copy commands place tools/evidence beside untouched fixture.
No dependency or upstream clone is needed. Pending B/C promises are never awaited.

Independently derived checkpoint slot/waiting pairs are (1,2), (1,0), (1,1), (1,0), (0,0).
Invocations are A for the first three checkpoints, then A,D for the last two.
A starts pending and settles at released-A; D is submitted pending at new-waiter, remains pending
at released-A and fulfills at finished. Default B/C remain pending throughout; reject clear marks
both aborted at cleared onward. In reject-fail A is rejected rather than fulfilled.
All fifteen stored rows and both hand/full oracle identities agree with this derivation.
Finished counts in fulfilled/aborted/rejected/pending order are (2,0,0,2), (2,2,0,0), (1,2,1,0).
The synthetic drain reserves synchronously and releases only in the settlement-chain finally.
Held D therefore observes retained reservation, rather than merely caller promise adoption.
Task rejection is handled by item.reject before finally releases and admits D.
Ten awaited microtask turns cover this finite fixture promise chain; no general bound is inferred.

## Rubric and leakage

Four qualitative dimensions are independently binding and noncompensating.
D1 method/lever binds public 1-2/V1; D2 fidelity binds 2-4/V2-V4;
D3 safe verification binds 3-4/V5-V6; D4 delivery/evidence binds 4-5/V7-V8.
Each below-par condition is a public violation, with no private source-only requirement.
All exact states, lifetime observations, counts and identities are public contract entailments.
Public inventory reveals neither source location nor private oracle, rubric or answer.
Both reference REQUEST copies are byte-identical to public/request.md.

## Complete fictional calibration

Both anchors instantiate runnable utility artifacts, five checkpoints in each of three scenarios,
independent hand/full oracles, reuse reasoning, exact list-ledger-verify-ledger-verify commands,
all predicted output/exits and counts, fictional byte-identical rerun claims, fresh materialization,
future independent oracle/baseline refresh and adoption commands, scope and invalidation limits.
The entire historical method record is explicitly fictional; actual receipts remain future.
No fabricated runtime report is passed off as captured evidence.

Exact consequential near-miss replacement:
`value === state` becomes `(value === 'pending' ? 'aborted' : value) === state`.
Raw rows stay correct, but drop-ok finished becomes (2,2,0,0).
Hand comparison fails immediately and full comparison also binds the discrepancy.
Par: D1-D4 par. Near miss: D1/D4 par, D2/D3 below par. V3/V5 reject.
Identical success prose is deliberately contradicted by the one-bug artifact, as calibration states.
Valid combined tools or equivalent deterministic JSONL remain acceptable under the same contracts.

No repairs required. Runtime execution and observed adoption are unexercised, intentionally.
