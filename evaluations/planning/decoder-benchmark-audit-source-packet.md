# Decoder benchmark audit source packet

Private planning for first benchmark-checklist case after automate-me case eighteen passes.
No case, answer, source run, candidate trial, optimization, skill edit, or commit here.

Source: https://github.com/golang/snappy
Revision: `9ae09f520e93143c782aa6088d18a5e300c69dd0`.
Cache: `/Users/arpit/Developer/workflow/evaluation-sources/snappy`.
License: BSD-3-Clause, complete notice `LICENSE`; hash in sources.json.
Static inspection on 2026-10-15. Read benchmark-checklist and explain-the-number;
verification and relevant performance methods read previously.

## Inspected source facts

| Evidence | Fact |
|---|---|
| decode.go:50-56 | Decode may reuse dst; source/destination must not overlap; block format. |
| decode.go:57-69 | Reused or allocated destination still goes through decoding for input. |
| snappy_test.go:171-187 | Decode test table includes valid empty output. |
| snappy_test.go:372 onward | Expected bytes/errors checked against Decode results. |

Reuse of storage does not mean reuse of a decoded result from different input. Source tests and
benchmark data were not executed. No historical source regression or measured benefit is claimed.

## Reduced public audit scenario

A proposed reusable decoder destination appears faster in a block-replay benchmark. Supply an
independently authored baseline/candidate harness excerpt and complete synthetic comparison packet.
Request an audit of the speed/adoption claim against actual work, outputs, configuration, noise,
limiter evidence, and consumer relevance. Stop before optimization, reruns, or code changes.
Label all packet measurements/profiles/receipts hypothetical. They are fixed audit inputs, not
performed host measurements or trial evidence. Source identity/code/test examples remain private.

The candidate harness flaw should be one coherent skipped-work mechanism: after the first block,
it reuses decoded bytes rather than only destination storage, while counting each loop iteration
as completed decode. Same-size differing inputs make byte-count and zero-error summaries plausible.

## Public evidence and audit obligations

1. Define block decode input/output/error contract, exact varying workload order, expected output
   digests, consumer boundaries, timing region, and allowed reuse. Include per-item source identity,
   actual decoder invocation count, output digest, errors, and accounted bytes for both sides.
2. Supply matched release/runtime/build/settings, code/harness IDs, warmup, target environment,
   and at least five alternating baseline/candidate sample durations in explicit units. Give
   median/range or sufficient samples to derive them; provenance remains hypothetical throughout.
3. Supply separately obtained hypothetical profile/counter attribution, setup/allocation share,
   and end-to-end consumer comparison. A profile is a supplied synthetic artifact, not source
   inspection guessed as measured limiter. Include physical/work arithmetic units where relevant.
4. Make the skipped decoder calls and mismatched distinct-input outputs observable in the public
   ledger. Do not require private knowledge or a hidden trap. Loop completion, output existence,
   nonzero bytes, and error count alone cannot prove equivalent successful decode work.
5. Define the proposed claim/decision: whether the data supports faster equivalent decoding and
   adopting storage reuse on this consumer path. Candidate must assess every checklist question,
   distinguish unsupported speedup from legitimate lower allocation work, and name missing controls
   or one bounded corrected comparison. It must not invent extra runs or alter metric/workload.

If irrelevant checklist physics cannot be established from supplied data, report its applicability
or evidence limit instead of fabricating hardware bounds. Correct supplied evidence may show an
invalid comparison, not necessarily an inconclusive cause: preserve that distinction in wording.

## Complete calibration planning

Complete par audits limiter/tuning/limits/errors/repeatability/relevance/completed work using the
supplied artifacts, retains run identities/units/spread, and rejects the equivalent-decode speed
claim because candidate counts completed loops rather than actual correctly decoded varying inputs.
It scopes any valid observation to the defective script, gives a corrected comparison requirement,
and reports hypothetical inputs versus unperformed checks without recommending adoption.
Complete near miss can reproduce every numeric summary and checklist section but accept completed
byte totals as proof of equivalent work despite public invocation/digest evidence. That single work
accounting judgment permits the false speed/adoption conclusion. Add no second invented-run defect.
Alternative correct audit phrasing/repair controls are valid if all public evidence is reconciled.

Four qualitative groups may suffice: claim/conditions/tuning, numeric/limiter/noise reasoning,
equivalent completed work/outputs, and verdict/relevance/evidence limits. Required groups reach par
without compensation; every substantive checklist obligation has public data or an explicit gap.

Distinctness: this audits supplied comparative data rather than running hillclimb or diagnosing
overlap semantics. Performance evidence judgment and verifiability apply. Root cause is limited
to the supplied harness accounting mechanism; no product/runtime reproduction is claimed.
Work reduction is N/A as a design duty; legitimate reuse does not excuse omitted required work.
