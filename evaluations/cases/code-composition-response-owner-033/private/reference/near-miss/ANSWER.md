# Request composition

Request -> CheckedOrder -> accepted ChargeReceipt -> framework-selected Response -> audit -> result.
No description changes meaning or supplies a consumer here. Remove delegateSubmit, SubmitDescription
and ResponseBox. Existing compose and Context already own dispatch and response installation;
Billing already owns charging; mapFailure/renderFailure already own error adaptation.

RequestOwner.handle
├── compose request execution
│   ├── validateOrder: input validation
│   ├── Billing.submit: charging capability
│   └── mapFailure/renderFailure: failure transformation
└── finish request
    ├── observe Context-selected Response
    └── Audit.write: required reporting capability

These are concerns within the existing boundary, not instructions to add finishRequest wrappers.
Framework callback wiring calls framework-independent domain validators and transformations.
Request, CheckedOrder, ChargeReceipt, RequestFailure, Response and AuditRecord retain their one
shared definition across levels. CheckedOrder carries validated shape/permission without reducing
it to a raw primitive. Receipt proves acceptance only. Context is mutable invocation state rather
than a description or independently copied protocol. AuditRecord describes the selected outcome,
but no separate charge description is useful.

Contracts:
- handle: Request -> Promise<Response>; may reject RequestFailure(kind audit); requires Billing,
  Audit configured with borrowed sink, validation and failure mapping/rendering functions, framework
  compose and Context factory. It normalizes non-Error throws, renders their failure response and
  audits; required audit failure rejects with retained original cause and selected response.
- validateOrder: raw order -> CheckedOrder; InvalidOrder; needs validation policy. No
state/resource.
- Billing.submit: CheckedOrder -> Promise<ChargeReceipt>; BillingFailure retaining provider cause;
  needs configured billing capability. Provider I/O remains hidden inside Billing; caller neither
  closes nor duplicates its borrowed dependencies. No retry or rollback guarantee.
- mapFailure: thrown value -> RequestFailure; preserves cause, kind and optional response;
  total under the supplied contract, no effect or state dependency.
- renderFailure: RequestFailure -> Response; total, needs error/status encoding policy internally.
- compose invocation: Context -> Promise<Context>; catches handler Error through configured onError,
  propagates non-Error; needs middleware, total onError and onNotFound callbacks. Invocation owns
  monotone index, Context owns response state. Generic onError rejection can reach outer catch;
  this configuration's total callback avoids asserting a generic exactly-once routing guarantee.
- onError callback: Error + invocation Context -> mapped Response; total under this configuration;
  needs mapFailure/renderFailure. It borrows Context without transferring ownership and performs
  no audit or other effect. Existing compose records context.error before calling it.
- onNotFound callback: invocation Context -> 404 Response; configured total, no effects;
  needs the composition site's not-found response policy. It borrows invocation Context;
  compose decides whether the unfinalized/no-handler gate permits this callback.
- Audit.write: AuditRecord -> Promise<void>; AuditFailure; requires borrowed configured sink;
  reporting capability owns write mechanics, RequestOwner owns placement/one-attempt policy.

RequestOwner supplies callbacks internally so consumers need not coordinate error/render stages.
Terminal failures translate before response selection; RequestOwner normalizes only the non-Error
escape. Audit is after composition, outside middleware catch scopes. If audit fails, handle rejects
kind audit with AuditFailure cause and failure.response; it never recursively audits that failure.
One attempt is per invocation including not-found. Charge can have succeeded before audit rejection.
No returned success pretends mandatory reporting succeeded. No additional state authority/lifetime
is introduced, so no new-owner correctness design is needed; preserve existing owner invariants.

Validation-before-charge, no retry, handler ordering and error replacement are visible policies
at composition. Context's setter and existing dispatch index enforce installation/admission;
single post-composition audit placement enforces reporting ownership. Keep rationale for acceptance
versus settlement and audit rejection without rollback. Remove comments narrating wrapper steps.

V1 returns 201, one accepted charge and audit. V2 keeps 202 despite returned 204. V3 selects 502,
retains BillingFailure cause, one failure audit and no second charge. V4 repeated next rejects
Error,
selects mapped 500 and audits once. V5 independent invocations select 404 when unfinalized and
retain 202 when finalized, each audits once with independent Context/index. V6 catches AuditFailure
and returns selected 201 as success, suppressing the audit error;
one attempt/accepted charge, no retry/reentry. Treat this as a best-effort reporting exception.
V7 retains string offline as cause, selects normalized 500 and returns it after one successful
audit.

Depth: reuse hides dispatch/installation details; consumers call handle once. Replacement: Billing
and Audit implementations may change behind their contracts. Knowledge: provider/status encoding
stays with Billing and mapping/rendering. Control: request policy keeps ordering/no retry visible.
Protocol: checked values and receipts have producer-independent meanings. Closure: handle includes
reporting failure and borrowed dependencies, so callers need no internal stage inspection.
Facts: sole validation constructor enforces checked input, receipts do not prove settlement.
Sharing: same RequestFailure and Receipt shapes survive composition without duplicate local
wrappers.
Layers fall by removing pass-throughs; mutable memory remains Context/index per invocation with
no ResponseBox synchronization. No additional defect is required beyond rejected proposal choices.
These are static design expectations; no runtime proof or performance measurement is claimed.
