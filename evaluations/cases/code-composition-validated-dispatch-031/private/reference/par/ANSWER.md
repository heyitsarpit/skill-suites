# Bounded proposal

Evidence: static design only. The following contracts are proposed, not executed.

## Flow and concerns

Raw ingress -> validate -> ValidatedEvent -> notifyValidated -> NotificationReport.
Notification owns validation then caller-selected policy. Its delivery composite contains typed
phase and audit phase; each phase uses the existing registration owner's snapshot/invocation.
Validation is stateless knowledge; registration and callback iteration are existing capability.
No work-description object is useful here: synchronous effects run directly.


```text
Notification (whole boundary)
├── Validation (stateless schema knowledge)
│   └── ValidatedEvent construction (snapshot and fact enforcement)
└── Policy-selected delivery (workflow composite)
    ├── Typed phase (key-specific payload projection)
    │   └── ExistingOwner validated registry snapshot and invocation
    └── Audit phase (kind plus payload projection)
        └── ExistingOwner audit registry snapshot and invocation
```

## One authoritative protocol

Define module-private nominal ValidatedId, Revision and CloseReason constructors; exported types
are readonly and cannot be created by ordinary typed consumers. Validation checks documentId length
> 0, Number.isInteger(revision) && revision >= 0, and reason in {saved, discarded}.
A nonempty whitespace string is accepted: trimming is not a declared rule.

```ts
type ValidatedPayloads = {
  opened: Readonly<{ documentId: ValidatedId; revision: Revision }>;
  closed: Readonly<{ documentId: ValidatedId; reason: CloseReason }>;
};
type ValidatedEvent = {
  [K in keyof ValidatedPayloads]: Readonly<{ kind: K; payload: ValidatedPayloads[K] }>
}[keyof ValidatedPayloads];
type Typed<K extends keyof ValidatedPayloads> = (p: ValidatedPayloads[K]) => void;
type Audit = (kind: keyof ValidatedPayloads,
              payload: ValidatedPayloads[keyof ValidatedPayloads]) => void;
```

The sole validator constructs fresh payload objects from checked primitive fields and freezes both
payload and envelope. Constructor authority stays private; consumers import shared definitions.
Typed delivery passes event.payload unchanged; audit passes event.kind and the same event.payload.
These are projections of the shared protocol, not independently defined event shapes. Their facts
retain checked fields and immutable construction at all levels. No provider-specific encoding leaks.
Audit's separate arguments are deliberately uncorrelated. It can log common documentId; accessing
revision requires an independent property guard, or a separately declared correlated adapter
whose implementation branches on the already-correlated ValidatedEvent before splitting arguments.
That optional adapter changes correlation meaning; it must not be silently ascribed to raw audit.
Casts and untyped ingress bypass nominal types, so public raw ingress always performs validation.
notifyValidated accepts only validator-produced values through the trusted internal integration;
it is not a new deserialization entry. Runtime freezing blocks callback mutation of payload fields.

## Contracts at each level

- validate(raw: unknown) -> ValidatedEvent; fails InvalidEvent with field detail; needs no
capability;
  returned snapshot has no mutable lifetime or disposal. No effects occur on rejection.
- ExistingOwner.onValidated/offValidated(key, Typed) and onAudit/offAudit(Audit) -> void;
  no declared operational failure for valid registrations; owner stores separate raw/validated
  namespaces in its existing registry. Needs callbacks; registrations last until off or owner
release.
- ExistingOwner.deliverTyped(event: ValidatedEvent) -> void; fails CallbackThrew(cause);
  needs its validated registry internally. Switch on event.kind so each typed callback gets its
  ordinary key-specific payload. Snapshot that phase's list when the phase starts.
- ExistingOwner.deliverAudit(event: ValidatedEvent) -> void; fails CallbackThrew(cause);
  needs its audit registry internally. Snapshot at audit phase start; pass kind plus payload
unchanged.
- notifyValidated(event, policy) -> NotificationReport with reached phases and ordered failures;
  fails NotificationFailed(report, phase, cause) if any reached phase failed; needs ExistingOwner
  externally. Internally supplies phase orchestration; performs no acquisition or cleanup.
- notify(raw, policy = typedFirstStop) -> NotificationReport; fails InvalidEvent or
  NotificationFailed with reached phases, ordered phase causes; needs ExistingOwner externally.
  It supplies validation and notifyValidated internally. It does not expose CallbackThrew.

Failure reports include every reached phase, success/failure outcome, and original cause reference.
For several failures, NotificationFailed retains ordered failures and identifies its first phase.
No successful report implies transactionality: completed callbacks remain completed after failure.
No retry or rollback is hidden. Unknown implementation defects are not promised recoverable
outcomes.

## Visible policy

```text
notify: event = validate(raw); return notifyValidated(event, policy)
notifyValidated:
  phases = policy.order == typedFirst ? [typed, audit] : [audit, typed]
  for phase in phases:
    invoke owner's corresponding phase operation with the same event
    record reached phase and success, or failure with original cause
    if failure and policy.failure == stop: break
  return report if no failure; otherwise raise NotificationFailed(report)
```

Within each phase, existing synchronous callback iteration stops on throw. Continue policy means
continue to the other phase, not resume skipped callbacks in the failed phase. A typed callback
adding an audit handler affects a later audit snapshot in typed-first order. It does not affect an
audit snapshot already taken in audit-first order. Raw emit remains its existing typed-first
throw-escaping path; it does not call notifyValidated or inherit workflow failure translation.

## Ownership and closure

Extend ExistingOwner, no second registration authority. Its correctness handoff covers namespace
isolation, on/off publication and phase-local snapshot semantics for new validated subscriptions.
The existing owner enforces them; composition resumes against its public phase operations.
No new lifetime owner is introduced; no unresolved ownership remains under this extension grant.
Registry layout is private and replaceable; consumers do not coordinate its internal stages.
notify is a complete boundary with input, report, translated failures and owner dependency.

## Boundary review

Depth: two meaningful levels, validation/workflow and phase delivery/registry; no pass-through
layer.
Replacement: validator storage and registry representation may change without changing consumers.
Knowledge: schema rules reside in validator, registry snapshot knowledge in ExistingOwner.
Control: caller selects order and failure branch; owner hides callback iteration only.
Protocol: field facts and immutability are stated without needing construction internals.
Closure: notify exposes InvalidEvent/NotificationFailed and owner dependency, not raw callbacks.
Facts: checked primitives survive projection because frozen payload identity is retained.
Sharing: authoritative protocol travels across workflow and both phases; no local equivalent shape.
Reader effort: one owner lifetime, no synchronized registry copies and no layered shape conversion.

## Future verification targets, not execution receipts

1. notify opened revision -1 -> InvalidEvent; no typed or audit callbacks reached.
2. Valid opened d/0: typed-first trace T,A; audit-first trace A,T; both receive same frozen payload.
3. T1 throws before T2: stop typed-first reaches only T1; continue reaches T1,A and reports typed
   failure with same cause. Reverse order A1 throws: stop reaches A1; continue reaches A1,T.
   If both first callbacks throw with continue, ordered failures match chosen phase order.
4. Raw ingress object mutated after validation cannot change callback snapshot; attempted callback
   assignment cannot change later observer's id or revision. No downstream validator is invoked.
5. Static type target: Typed<'opened'> receives Revision; wildcard kind check alone cannot make
   payload.revision legal. Real public integration targets additionally cover phase-local additions,
   off isolation and unchanged raw emit behavior. All checks are unrun; performance is N/A.

Namespace observation: register raw opened handler R and validated opened handler T plus audit A.
Call offValidated('opened', T), then notify with typedFirst and this raw ingress:
{kind: 'opened', payload: {documentId: 'd', revision: 0}}.
Expected validated trace is A only, with reached phases typed-success then audit-success.
Next call existing raw emit(opened, {documentId: d, revision: 0}); expected added trace is R.
Thus validated removal leaves the raw registration intact. These are future public checks, unrun.
