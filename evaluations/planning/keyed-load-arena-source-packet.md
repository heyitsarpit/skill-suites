# Keyed load arena source packet

Private planning for first arena case after runtime-verification case fifteen passes.
No candidate proposals, case, answer, source run, model trial, skill edit, or commit authored here.

Source: https://github.com/golang/groupcache
Revision: `2c02b8208cf8c02a3e358cb1d9b60950647543fc`.
Cache: `/Users/arpit/Developer/workflow/evaluation-sources/groupcache`.
License: Apache-2.0, complete notice `LICENSE`; hash in sources.json.
Static inspection on 2026-10-15. Read arena; coordination, orchestration, correctness,
verification, and intent-alignment owners are referenced for assigned role boundaries.

## Inspected facts

| Evidence | Fact |
|---|---|
| singleflight/singleflight.go:23-34 | Group owns keyed flight records and result synchronization. |
| singleflight/singleflight.go:42-54 | Same-key joins; leader installs flight before work. |
| singleflight/singleflight.go:56-61 | Result publication, waiter release, then registry deletion. |
| singleflight/singleflight_test.go:41-52 | Error identity asserted. |
| singleflight/singleflight_test.go:55-84 | Overlapping same-key callers share one loader result. |

This is in-flight reuse, not persistent caching. Release precedes deletion; an arriving caller may
join a completed record briefly. Panic/cancellation semantics are absent. No source tests executed.

## Independently authored arena input

A Go metadata service needs one shared load for overlapping same-key reads and a fresh load after
a flight retires, with useful diagnostics for which callers shared work. Supply a reduced public
brief, binding criteria, and two complete synthetic candidate design artifacts with bounded checks,
assumptions, alternatives, interface/caller shapes, and state transitions. Do not copy source code.

Suggested A: one clear flight owner and explicit retirement, but weak diagnostic join accounting.
Suggested B: rich flight/caller diagnostic records and good public failure observations, but its
persistent result store violates the fresh-after-retirement requirement. Each must be complete
and independently reasoned, not fragments made only to dictate the winner. The author may change
these strengths/weaknesses if requirements and complete calibration remain traceable.
Label both as synthetic authored proposals, not actual model runs or historical independent agents.
Provide genuine candidate independence during future trial dispatch when testing that stage.

## Scope and actual method-fit outputs

This fixture may exercise arena's judge/integrate/check stages on supplied completed candidates.
Do not claim it measures candidate spawning/generation unless a future authorized trial actually
performs those stages. Require at least two completed candidate artifacts for comparison.
Supply configured role/independence requirements and one original brief; missing mandatory role
capability is BLOCKED, not replaced by fabricated judge/checker participation.

Judge reads every artifact end to end and scores every criterion, recommends base with evidence,
and stays read-only. Integrator independently scores all candidates, reconciles disagreement using
artifacts, selects a base, rereads sources before grafting, and produces one coherent combined
artifact with adopted/rejected ideas and source mapping. A comparison essay is insufficient.
Checker assesses the combined artifact against original obligations and concrete vectors; records
PASS/ISSUES/BLOCKED, snapshot, conditions, proof and gaps. Recheck changed gates before completion.
Return combined interface/transition/diagnostic protocol artifact, both score sets, reconciliation,
base rationale, graft sources, rejections/dropouts, and verification. No workflow Spec is mandatory.

## Public adaptation and semantic constraints

1. Normal loader value/error returns only; no panic, cancellation, timeout, distributed sharing,
   recursive same-key loads, or mutable shared results. State key identity and group scope.
2. Define retirement boundary explicitly. New reads after retirement invoke a new loader; sharing
   in-flight work must not accidentally add persistent memoization or change caller error identity.
3. Introduce diagnostics as an explicit adaptation: immutable flight ID/key/join-count/outcome
   records, with declared observation points and bounded retention/lifetime. Do not copy a second
   mutable result authority into the integration merely to obtain reporting fields.
4. Supply overlap and retirement vectors, same-key errors, independent-key progress, and diagnostic
   consistency with loader counts. Public obligations must make each graft's consequences testable.
5. Define combined-artifact checks appropriate to a design proposal: complete transition replay,
   public caller traces, protocol closure and evidence citations. Runnable implementation checks
   are optional only if requested; static reasoning is not executed runtime proof.

## Complete calibration planning

Complete par integrates A's lifetime authority with B's useful diagnostics, or another defensible
base/graft combination meeting every criterion. It shows independent complete scoring, artifact-
bound reconciliation, adopted/rejected ideas, coherent final protocols, and combined verification.
If a candidate contributes no improvement, preserve the base and explain; porting is not a quota.
Complete near miss may match all scoring/integration paperwork but graft B's persistent result
store with its diagnostics, suppressing the next load after retirement. That single lifetime defect
must fail the fresh-load vector in combined verification despite appealing candidate scores.
Use a complete synthetic checker record and clearly disclosed outcomes; no performed-run claims.
Future trial activity provenance is separate and cannot be satisfied by fictional role receipts.

Four qualitative groups may suffice: complete evidence-bound comparison, independent reconciliation,
coherent selection/grafts, and combined verification/provenance. All required groups reach par;
private expectations must be entailed by public criteria/vectors, not source implementation.

Distinctness: this case compares and synthesizes competing artifacts; earlier keyed-load to-spec
case designed a contract from a request. Correctness, work reduction, and verifiability apply.
Performance is N/A absent measured requirements; root cause is N/A absent reproduced incident.
