# Derive guidance: shared jobs and retained results

Use derive-guidance to turn the supplied learning into reusable guidance for job-design reviews.
Return a proposal here. Do not edit files, run jobs, search history, or claim the rule is accepted.
All records below are independently authored synthetic examples, not historical incidents or runs.

## R1. Required output and authority

Return the thinking gap, corrected mental model, evidence and a concise proposed guidance patch.
The patch belongs to the existing `guidance/job-design.md` owner below. Name its trigger and kind.
Explain why existing guidance was insufficient. Keep the patch distinct from an accepted rule.
Check the model against A, B and C; do not turn a condition from A into a universal policy.
Propose a structural check for the recurring mistake. Show expected rejection and acceptance traces,
including boundary times. These are design vectors, not executed test results.
No Plan, Spec or Task edits are authorized. Return material contract questions to the caller.

## R2. Existing guidance supplied in full

Owner: `guidance/job-design.md`. Kind: principle. Trigger: reviewing shared job designs.
Current text: "For equivalent simultaneous requests, consider sharing one expensive job.
Preserve each caller's result contract and report errors to every participating caller."
There is no separate retention guidance or existing lifetime check in this bounded project.
The user has accepted the request contracts below, but has not accepted a guidance change.

## A. Preview requests: learning and correction

Consumer: the preview service. Contract: overlapping requests for the same document revision share
one render. Every request after settlement must start a fresh render, even for the same revision.
The attempted design used one map for both active jobs and settled successful results.
Synthetic design trace: p1 starts revision r7 at t0; p2 joins at t1; render settles at t2.
p3 requests r7 at t3 and receives the t2 result without a new render. This violates the contract.
Correction: keep an active-job registry; remove its entry at settlement, on success or failure.
Settlement publishes the result to participating callers before removal can admit a later job.
Learning: "We treated equivalent keys as permission to reuse results forever."

## B. Policy checks: independent transfer case

Consumer: a policy gateway. Contract: overlapping checks for account a9 share one check.
Once the check settles, the next request must consult policy again, even after an error.
Synthetic design trace: q1 starts at t0; q2 joins at t1; check rejects at t2; q3 arrives at t3.
The attempted design kept the rejected job in its map. q3 received the old rejection.
Correction: retire the active entry on both outcomes; q3 starts a new check.
The policy revision may change independently of the request key.

## C. Catalogue thumbnails: bounded exception

Consumer: a thumbnail catalogue. Contract: overlapping requests share one generation.
Successful results may be reused for the same content hash for 30 seconds from settlement.
Failures may not be cached. At exactly expiry, start a new generation.
Synthetic valid trace: c1 starts hash h4 at t0 and settles successfully at t5.
c2 at t34 reuses the result; c3 at t35 starts a new generation. A failure at t5 admits c2 at t6.
The active registry and success cache have separate owners and expiry metadata.
This accepted contract must remain possible under the proposed guidance.

## R3. Binding checks

Your guidance must distinguish request equivalence, active-job lifetime and result freshness.
Account for success, failure and exact expiry. Preserve C's accepted cache exception.
Use A as the original failure and B as a different case; use C to challenge overgeneralization.
Keep claims within supplied design evidence. No measured speedup or live reproduction is supplied.
Explain what the model changes about a future review decision and what judgment remains human.
