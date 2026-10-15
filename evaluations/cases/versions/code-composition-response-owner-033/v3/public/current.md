# Request boundary and reporting policy

This is a fictional bounded service design inspired by Hono middleware dispatch. Domain names and
reporting policy below are adaptations, not claims about Hono. No implementation or execution is
requested.

## Framework behavior in this adaptation

`RequestOwner.handle(Request)` returns `Promise<Response>` and uses one `Context` per invocation.
`Context` holds `routeIndex`, `error`, `res` and `finalized`; setting `res` finalizes it.
The existing `compose(stack, onError, onNotFound)` runs middleware in order and unwinds awaited
`next` calls. Its invocation-local monotone dispatch index rejects repeated `next`. A handler's
awaited `next` rejection is inside that handler's catch scope. Error values route to `onError`
when configured; non-Error throws propagate. `onError` rejection can reach an outer handler catch;
there is no global exactly-once error-handler guarantee. Returned responses install only when
Context is unfinalized, except an error-handler response may replace a finalized response.
`onNotFound` runs only when there is no handler and Context is unfinalized. See the source excerpt
and its source limits in `hono-compose.md`.

## Domain and reporting facts

`Billing.submit(CheckedOrder)` directly performs the charge and returns `ChargeReceipt`.
`CheckedOrder` establishes order shape and permission; `validateOrder` is its sole constructor.
`ChargeReceipt` establishes provider acceptance, not settlement. Provider errors are
`BillingFailure` with cause retained. `mapFailure(error)` constructs `RequestFailure` with cause
retained; `renderFailure(RequestFailure)` constructs a `Response`.

`Audit.write(AuditRecord)` records an accepted charge or request failure. It may reject with
`AuditFailure`. It borrows a configured sink and does not close it. The reporting policy requires
one attempt for the selected outcome in each request invocation.

## Public completion policy

Validate before charging; charge at most once and do not retry. Terminal failures map through
`mapFailure` and `renderFailure`. Preserve a normal finalized response on successful unwind; a
mapped error response may replace it. After response selection, make one required audit attempt.
If that attempt rejects, `handle` rejects with `RequestFailure` of kind `audit`, retaining the
`AuditFailure` cause and selected response in `failure.response`. Do not route this reporting
failure back through middleware or return the selected response as HTTP success. A charge may have
been accepted before `handle` rejects; no rollback is promised.

A non-Error throw is normalized at the request boundary into `RequestFailure` of kind `unexpected`,
with the original value as cause; its response is rendered and audited once. The configured error
handler only maps and renders and does not throw under this fictional contract.

## Static public outcomes

These are design expectations, not observed executions.

- V1: valid order, accepted receipt, route returns 201: `handle` returns 201, one charge, one audit.
- V2: route finalizes 202; outer successful middleware returns 204: selected response stays 202.
- V3: route finalizes 202 then throws `BillingFailure`: mapped 502 replaces 202, cause retained,
  one failure audit, no second charge.
- V4: middleware awaits `next` twice: second call rejects `Error`; mapped 500 selected, one audit.
- V5: no handler selects 404 when unfinalized and keeps 202 when finalized; each invocation audits
  once with independent Context and dispatch index.
- V6: V1 audit rejects: `handle` rejects kind `audit`, retains the original `AuditFailure` and
  selected 201, one audit attempt, one accepted charge, no retry or middleware reentry.
- V7: route throws string `offline`: compose propagates it; the request boundary normalizes it,
  selects 500, audits once, and returns 500 if audit succeeds. The string remains the cause.
