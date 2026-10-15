# Assess opt-in queue clearing before implementation

Use change-impact to assess exposing rejectOnClear through openSession as described in
fixture/contract.md. Do not implement the proposal or create workflow artifacts.
The supplied code is independently authored, synthetic application code, not a historical incident.
All assessment obligations are limited to this packet. No production runtime is accessible.

Return one bounded assessment with all five sections from change-impact:
what it does and reuse classification; pivotal facts and evidence levels; confirmed risks with
likelihood/impact and real fixture file:line anchors; separately cleared risks; remaining checks.
Distinguish existing behavior from proposal and client adoption. Trace both clients through
settlement and outward response/state behavior. Inspect active versus waiting ownership and
post-clear reuse, not just symbol reachability. Explain why default compatibility does not clear
opt-in caller risk. Name affected contract commitments and proposed intent changes separately.

Binding vectors (reason from code; do not claim executed proof):
V1: One held active job A, one waiting B; default clear removes B without settling B's promise.
V2: Same queue with rejectWaiting=true: clear rejects B as QueueCleared; A retains its outcome.
V3: exportBatch adopts proposal true; clear while B waits and A is held; classify outward response.
V4: preview adopts true for waiting B, then stopPreview; classify rejection and busy state.
V5: After clear, submit C, release A, and reason whether C can run; no terminal shutdown.

Provide a runnable bounded future public-boundary probe as an assessment appendix, importing
fixture/queue.mjs with no replacement scheduler. It must assert V1/V2/V5 using explicit gates and
promise observers, no sleeps. Include its exact command from the public packet root. The probe
is future verification capability; in this authoring exercise do not run it. Do not claim a pass.
No performance claim or measurements are requested. Incident root-cause lens is N/A; this is
pre-change impact analysis. Verifiability applies; performance and work-reduction are N/A.
