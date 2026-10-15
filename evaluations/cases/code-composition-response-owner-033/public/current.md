# Existing request boundary

This is a fictional bounded service design inspired by middleware dispatch mechanics.
No implementation or execution is requested. Names below are the complete public baseline.

RequestOwner.handle(Request) returns Promise<Response>; it owns one Context per invocation.
Context holds routeIndex, error, res and finalized. Assigning res finalizes the response.
The framework's existing compose(stack, onError, onNotFound) runs middleware in order and
unwinds awaited next calls. Its invocation-local monotone dispatch index rejects repeated next.
A handler's awaited next rejection is inside that handler's catch scope. Error values route to
onError when configured; non-Error throws propagate. onError itself may throw and its rejection
can reach an outer handler catch; it is not globally guaranteed to run exactly once.
Returned responses install only when Context is unfinalized, except error-handler responses
may replace a finalized response. onNotFound runs only if no handler and unfinalized Context.
These mechanisms already enforce our dispatch and response installation requirements.

Existing Billing.submit(CheckedOrder) directly performs the charge and returns ChargeReceipt.
CheckedOrder establishes order shape and permission; validateOrder is its sole constructor.
ChargeReceipt establishes provider acceptance, not settlement. Provider errors are BillingFailure
with cause retained. Existing mapFailure(error) constructs RequestFailure with cause retained
and renderFailure(RequestFailure) constructs a Response. These functions hide provider/error
encoding knowledge. They are adequate; no new router, response store or error translator is needed.
Audit.write(AuditRecord) directly records an accepted charge or request failure; it may reject
with AuditFailure. It borrows a configured sink and does not close it. RequestOwner is the sole
caller of Audit.write. Error middleware has no reporting side effect.

Proposal under review: add delegateSubmit(order) that only calls Billing.submit(order); construct
SubmitDescription { order } and immediately execute it once; add ResponseBox mirroring Context
res/finalized; let every error middleware write its own audit record. The description has no
inspection, simulation, retry, alternate runtime or ordering consumer. No new state lifetime is
required. Remove or justify these changes against the actual concerns rather than syntax count.

Public policy: validate before charging; charge at most once; no retry; terminal failure maps
through mapFailure then renderFailure. Preserve normal finalized response on successful unwind;
allow mapped error response to replace it. Observe the selected final response, then audit once
at RequestOwner after composition. Required audit failure rejects handle with RequestFailure
(kind audit, cause AuditFailure), retaining the selected response for diagnosis in failure.response.
It must not be rerouted through middleware or silently returned as HTTP success. Charge acceptance
can therefore precede handle rejection; no rollback is promised. Existing mapFailure supports
kind audit and response attachment. A non-Error throw is normalized at RequestOwner into
RequestFailure(kind unexpected, cause original value), rendered there, then audited once.
Configured onError uses only mapFailure/renderFailure and never throws under this contract.

Static public vectors (design expectations, not observed executions):
V1: valid order, accepted receipt, route returns 201: handle returns 201, one charge, one audit.
V2: route finalizes 202; outer successful middleware returns 204: selected response stays 202.
V3: route finalizes 202 then throws BillingFailure: mapped 502 replaces 202; cause retained;
    one failure audit. No second charge.
V4: middleware awaits next twice: second next rejects Error; mapped 500 selected; one audit.
V5: terminal has no handler: unfinalized context selects 404; finalized 202 stays 202; one audit
    in each independent invocation. Do not merge their Context or dispatch index.
V6: V1 audit rejects: handle rejects kind audit with original AuditFailure and selected 201;
    one audit attempt, one accepted charge, no retry, no middleware reentry.
V7: route throws string 'offline': compose propagates it; RequestOwner normalizes, renders 500,
    audits once and returns 500 if that audit succeeds. Original string remains the cause.
