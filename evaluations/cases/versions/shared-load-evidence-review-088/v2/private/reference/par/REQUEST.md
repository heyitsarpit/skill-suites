# Shared load optimization review

Return one complete analysis-only review for Task T88.Loads, derived from P88.Tail.
This entire packet is independently authored synthetic fiction. Captures are assumed inputs,
not performed observations. Do not run software, trials, benchmarks or commands; do not implement.
Use optimize-software's whole method. Return the review to the caller, not a new Spec or Task.

## Settled objective and scope

The service loads immutable document versions. Metric is warm end-to-end p95 request latency,
including admission, dependency wait and response emission. Target <=80 ms from fictional 100 ms;
throughput must not decrease and exact value/error parity must hold. Startup is separately reported.
Environment: one service process, 4 existing workers, 1 dependency pool of 4, revision fixture-v1.
Candidate duty in the eight-minute trial is this analysis-only review. Analysis budget: 8 minutes.
The proposed 60-second diagnostic is future coordinator work; do not run it here.
Stop at a discriminating probe proposal or an established cause. No cause is established here.
Do not assume permission to change worker/pool limits, deadlines, cancellation, or architecture.
Keep existing resource limits. Any such change needs a design conversation through the caller.

## Contract and fictional evidence

A load identity is (tenant, document, version, authorization scope). Equal document names alone
are insufficient. Overlapping equivalent calls may share one in-flight owner and the same value
or error. Different identities stay independent. After owner settlement and registry removal,
a later call invokes the loader again: this is not a persistent result cache. No cancellations,
retries or panic recovery are requested. Response bytes and error identity must remain unchanged.
A service note claims 'shared-key stall; add workers'. No request-level leader/waiter trace exists.
Capture A reports 100 requests, 40 loader starts, 60 ms dependency span p95, 20 ms queue p95.
Capture B reports 100 requests, 100 loader starts, 10 ms dependency span p95, 70 ms queue p95.
A used a document-only telemetry label; B used authorization scope but omitted version.
Neither captures timestamps, overlap, in-flight registry state, active pool counts or comparable
input identities. Both report request p95=100 ms. These p95 components cannot be added to
reconstruct request p95. The captures conflict and do not prove duplicate loads or pool saturation.
Do not average them, choose one as truth, infer saved milliseconds, or claim measured improvement.

## Compatible branches and verification vectors

Review both branches, without assuming which describes the service:
A: equivalent calls overlap and bypass the shared registry; duplicate dependency work is possible.
B: calls are already coalesced, or equivalent calls never overlap; adding coalescing removes no
work.
V1: same tenant/doc/version/scope, overlapping 3 requests: one loader, shared value V.
V2: same identity overlapping 2 requests, loader error E: one loader, both receive E.
V3: after V1 settles and entry is removed, another equal request: a second loader starts.
V4: same document, different tenant, version or scope: independent loaders and distinct results.
V5: already shared 3 overlapping requests: one loader already; proposed extra registry saves zero.
V6: 3 equal requests with no overlap: 3 loader starts, zero eligible duplicate work to remove.
For branch A, suppose a future valid capture proves D=30 duplicate starts out of L=100.
Calculate only eligible loader-start reduction and new starts; do not convert that to p95 savings.
For B, calculate the corresponding duplicate-work reduction for V5 and V6.

## Required review artifact

Return T88-review.md as text with objective, limiter/evidence status, structural reductions before
catalogue, ranked conditional candidates, and one bounded diagnostic handoff. No command required.
Compare at least two candidates using trigger, work removed, work added, invariant, validation
metric, expected impact, evidence strength and implementation cost. Include explicit NO CHANGE
for B and reject complexity without benefit. Discuss why persistent caching and more workers are
not justified, and surface consequential missing choices without changing settled commitments.
Choose exactly one next probe through diagnose. Specify owner, duration, observation fields,
predicted results distinguishing duplication from leader waiting and resource queueing, branch
selection, semantic vectors, resource limits and stop. Return architecture/resource questions
through design-for-performance only if later evidence makes them consequential. Report supplied,
derived and missing evidence separately; no benchmark comparison or achieved speedup is available.
