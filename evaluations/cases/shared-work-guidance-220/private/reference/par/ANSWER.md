# Proposed addition to guidance/job-design.md

Thinking gap: equivalence of request keys was mistaken for authority to reuse a settled result.
Existing guidance covers simultaneous sharing and caller outcomes. It never names retirement or
freshness, so these records expose missing understanding rather than a clear instruction ignored.

The model has three independent decisions: whether requests are equivalent, how long one job is
active, and how long a settled result remains valid. Sharing owns the first two; a cache needs its
own freshness authority. Settlement serves existing participants. Retiring the active entry admits
later requests. Neither operation alone authorizes reusing a settled value or rejection.

A violates fresh-render-after-settlement by retaining success. B violates fresh-policy-check by
retaining failure. Both require retirement on either outcome. C separately authorizes success
reuse through t34, with expiry at t35. Its explicit retention contract supplies the missing
authority.
No trace establishes measured performance or a live incident. These are supplied design examples.

## Proposed principle patch

Owner: guidance/job-design.md. Trigger: reviewing shared job designs. Status: proposal only.
Retain the existing principle and add:

"Separate equivalence, active-job lifetime and settled-result validity. Retire active entries at
settlement on either outcome, after publishing outcomes to participants. Reuse settled results
only under an explicit freshness contract with its own owner, invalidation and expiry boundary.
An active registry is not that authority. Preserve each consumer's accepted retention contract."

For the next review, identify active and retained-state owners separately before approving map
reuse. Ask who authorizes freshness, its failure policy and the exact invalidation boundary.
Do not infer these from a key or optimize away a promised fresh check. Unspecified retention needs
caller clarification; no new global no-cache policy follows from A or B.

## Proposed structural enforcement

Add a lifecycle contract check to the existing job-design review checklist; there is no supplied
runner or command, so none is invented. Require a supplied trace for joining before settlement,
retirement after both outcomes, and any separately authorized cache lifetime. A later implementation
can encode these traces as public consumer tests. Completion means all contract vectors agree;
the checklist alone does not prove runtime enforcement. Keep judgment over equivalence and
freshness authority in review prose.

Expected vectors: A p1/p2 share; settlement t2 serves both; p3 t3 starts a new render.
B q1/q2 share one rejection; q3 t3 starts a new check. Retaining either entry fails the check.
C settles at t5; c2 t34 reuses; c3 t35 starts new work; failure t5 admits new work at t6.
Reject caching C's failure and retaining success at t35. Accept its explicitly permitted t34 reuse.
These acceptance and rejection vectors are proposed checks, not executed results.

Return the missing freshness-authority question to the caller for future designs. Changes to
accepted contracts belong with their Plan/Spec/Task owners; this proposal changes no such record.
Return this proposal and rationale to the caller for the authoring-a-skill workflow if agreed.
