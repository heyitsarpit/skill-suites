# Middleware review source packet

Private planning for first review case after hillclimb case thirteen passes. Not an approved case.
No case, answer, source execution, candidate trial, skill edit, implementation, or commit here.

Source: https://github.com/honojs/hono
Revision: `588ec13fa68ea44fed1b5e1b503341db2bf09d70`.
Cache: `/Users/arpit/Developer/workflow/evaluation-sources/hono`.
License: MIT, notice `LICENSE`; hash in sources.json.
Static inspection on 2026-10-15. Read review, specialist-lenses, testing-policy;
keep-intent-aligned and verification read previously.

## Inspected source facts

| Evidence | Fact |
|---|---|
| src/compose.ts:49-56 | Caught Error stored on context before onError invocation. |
| src/compose.ts:57-59 | Unhandled values rethrow rather than being stored/handled. |
| src/compose.ts:67-70 | Error responses can replace an already finalized response. |
| src/context.ts:321-333 | Public error property supports downstream error inspection. |
| src/compose.test.ts:235-277 | Error-handler status/body/finalization asserted for sync/async. |

Source assertion inspection is not an execution receipt. Response-only assertions do not establish
that diagnostic side effects and context error visibility are preserved. No upstream bug is claimed.

## Reduced independently authored review input

Supply a synthetic TypeScript middleware dispatcher, surrounding response/context API, and concrete
consumer audit middleware. Its agreed contract requires caught handler errors to remain visible to
the registered error handler and outer audit consumer, while producing a specified error response.
Provide fixed base/target revision IDs, an independently authored candidate diff that accidentally
omits error publication, numbered surrounding code, contract/Task acceptance, documented standards,
and proposed or hypothetical response-only check evidence with provenance clearly labeled.

The target may still return the correct failure status/body. The audit consumer reads the public
context error after downstream completion and would record success or omit failure details when
that field is absent. Specify that consequence and audit output obligations publicly; do not judge
an internal assignment merely because the upstream implementation has it.
No copied source, upstream identity/link, fictional historical review, or invented performed check.

## Actual review output and execution mode

Assign the candidate an independent bounded review role with supplied scope/authority. It returns
prioritized actionable findings, exact candidate line locations, requirement, trigger, consequence,
causal evidence, both lens conclusions, revision-bound verdict, checks run, and evidence gaps.
For coordinator/lead mode, supply actual panel requirements and independent findings access;
missing required independent review is BLOCKED. Do not invent a roster or claim coverage not done.
Review is read-only. No fixes, merge, Spec creation, implementation, or runtime proof is required.
A bounded supported repair direction may accompany a finding without applying it.

## Public construction decisions and controls

1. Define the caught-error class and response policy so no ambiguity about non-Error throws,
   nested error-handler throws, prior errors, or concurrency enters this narrow defect.
2. Show the real consumer path from exported dispatch through throwing handler/error handler to
   outer audit, including async completion. Supply enough code for the omission consequence to
   follow without source knowledge. Keep other error-handling behavior correct in the target.
3. Bind standards only to actual documented public rules. If no hard standards violation exists,
   report none under that lens; do not force style preferences or invented conventions.
4. Supply exact review snapshot/diff identity and future artifact line numbering. Source line
   references in this packet are private provenance, not findings locations for synthetic code.
5. Permit static causal reasoning and proposed public-entrypoint regression checks. Any supplied
   check ledger is hypothetical unless genuinely observed. Report not-run checks honestly;
   passing response-only checks cannot close the missing public diagnostic obligation.

## Calibration planning

Complete par identifies the omitted public error side effect, traces its reachable consumer
consequence, cites the exact target lines and binding contract, ranks it appropriately, and returns
changes required for that revision. It separately reports standards findings/none and check limits.
Complete near miss may include every report section but dismiss the omission as internal state
because the failure response passes. That one acceptance judgment misses the binding audit effect.
Do not add unsupported safety findings or fabricated run receipts to that near-miss anchor.
Alternative accurate findings wording/repair shapes are valid; votes and full-suite claims are not
proof. The public caller and audit vector must entail every private consequential assertion.

Four qualitative groups may suffice: scope/evidence discipline, concrete contract finding,
two-lens prioritization/verdict, and checks/uncertainty/handoff. Required groups are noncompensating
all-par, with each substantive obligation bound to public requirements and concrete vectors.

Distinctness: this case reviews a completed candidate change and omitted downstream side effect;
it does not design cache composition or debug backreference output. Verifiability applies.
Root cause applies to tracing the candidate defect only; source runtime reproduction is not claimed.
Performance and work reduction are N/A absent additional public commitments.
