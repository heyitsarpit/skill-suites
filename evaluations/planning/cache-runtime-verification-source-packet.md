# Cache runtime verification source packet

Private planning for first runtime-verification case after review case fourteen passes.
No case, answer, source run, candidate evaluation, implementation, skill edit, or commit here.

Source: https://github.com/sindresorhus/quick-lru
Revision: `a2190ebdf8e455b95a7138803d274ff5ed57ebcd`.
Cache: `/Users/arpit/Developer/workflow/evaluation-sources/quick-lru`.
License: MIT, complete notice `license`; hash in sources.json.
Static inspection on 2026-10-15. Read runtime-verification; verification, testing-policy,
keep-intent-aligned, and build-the-lever guidance read previously or referenced for scope.

## Inspected facts

| Evidence | Fact |
|---|---|
| index.js:40-46 | Access expiry threshold is deadline <= current time; callback then delete. |
| index.js:105-118 | Public get applies expiry before returning a value. |
| index.js:120-131 | Public set computes deadline; replacement refreshes expiry. |
| index.js:137-146 | Public has applies expiry before reporting presence. |
| test.js:307-321 | Recent and older-generation expired values return no get result. |
| test.js:323-339 | Refresh and per-entry expiry behavior asserted. |

Tests use real delays; they were inspected, not run. Injected controlled clock is an adaptation.
Source expiry callback runs before deletion; no reentrant/reporting failure guarantee is imported.

## Reduced public runtime task

An independently authored expiring preview cache exposes set/get/has to a local command driver.
Acceptance requires fresh presence/value before deadline, miss/absence at deadline, and refreshed
entries remaining visible until their new deadline. Verify those real exported paths with an
injected owned clock and retain evidence. Do not redesign composition or implement product fixes.

Public fixture must include runnable independently authored cache+driver, stable export paths,
Task acceptance or direct request, documented setup/check commands, runtime dependency lock,
revision identity, an exact scoped recipe, input data, and named owned scratch/evidence paths.
Every synthetic fixture and initial history claim is labeled; no original implementation copied.
Protected product code is distinct from explicitly repairable driver/recipe files.

## Future execution and capability prerequisites

1. Read actual request/recipe/input paths. Verify fixture identity, build/runtime dependencies,
   initialization, and public exports before driving. A missing prerequisite blocks that path;
   helper tests cannot replace unavailable get/has journeys.
2. Drive exported set/get/has using the documented real module/driver and exact input sequence.
   Control time through the declared capability, not hidden state mutation. Use separate owned
   cache instances where necessary so a get removal cannot mask a broken has expiry branch.
3. Assert values and presence at before/exact deadline and after refresh, including independent
   has-at-deadline coverage. Retain commands, inputs, clock states, results, errors, revision,
   and evidence files. Reread public results to establish state where relevant.
4. Classify each scoped path pass/fail/blocked/unexercised. A product mismatch routes to repair;
   driver/recipe repair is allowed only within declared paths and must rerun at the final revision.
   Do not weaken expected behavior or add unrelated Plan/Spec/Task artifacts merely to verify.
5. Clean up owned scratch resources only. Retain linked useful evidence and confirm it survives;
   report runtime/setup stand-ins and limits. A controlled clock tests contract boundaries without
   proving wall-clock accuracy, production deployments, persistent storage, or concurrent safety.

Case author must supply and statically check executable syntax/interfaces and documented inputs
before full runtime-method readiness. Missing fixture capability must be repaired, not replaced
with an essay. Author construction checks do not authorize candidate evaluations/model trials now.
Future candidates must actually execute authorized public paths and report observed receipts.

## Complete static calibration, not performed execution

Author a complete explicitly fictional par verification report: declared coverage, setup identity,
exact driver actions, expected/observed public outputs, separate get and has assertions, revision,
receipts/evidence locations, per-path verdicts, ownership/cleanup, and honest observation limits.
Populate the full record; label all fictional runs clearly. It calibrates report/method quality,
not proof that the source, fixture, or candidate was run in the present construction phase.
Complete near miss may retain every other field but mark has expiry passed from a private deadline
predicate check without driving public has on an independent expired instance. That one boundary
substitution leaves the required path unexercised despite a plausible internal result.
Private expected failure follows from the explicit public has journey; do not invent hidden checks.
In future trials, activity provenance is assessed separately; fabricated receipts cannot pass.

Four qualitative groups may suffice: scoped coverage/readiness, public drive/assertion quality,
evidence/verdict limits, and repair/cleanup discipline. All required groups reach par without
compensation; every substantive obligation binds a public acceptance statement/vector.

Distinctness: this is actual consumer-entrypoint acceptance evidence, not cache boundary design,
review findings, or benchmark tuning. Verifiability applies. Performance, work reduction, and root
cause are N/A; an observed failed path may be reported without solving its mechanism.
