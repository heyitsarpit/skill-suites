# Validated notification proposal

This is a static design proposal. No code or checks were run.

Add `notify(kind, rawPayload, policy?)` and a separate validated subscription surface to the
existing bus. Keep `emit`, `on` and their raw behavior intact. The bus owner supplies registration
and synchronous callback invocation; the new path supplies ingress validation, phase choice and
failure reporting. Callers depend on `notify` and subscription methods, not registry internals.

One possible type sketch is:

```ts
type Events = {
  opened: { documentId: string; revision: number };
  closed: { documentId: string; reason: string };
};
type Key = keyof Events;
type Snapshot = { [K in Key]: Readonly<{ kind: K; payload: Readonly<Events[K]> }> }[Key];
type Policy = {
  order: 'typed-first' | 'audit-first';
  failure: 'stop' | 'continue';
};
type Failure = { phase: 'typed' | 'audit'; cause: unknown };
type NotificationFailed = {
  name: 'NotificationFailed';
  reached: ReadonlyArray<{ phase: 'typed' | 'audit'; outcome: 'ok' | 'failed' }>;
  failures: ReadonlyArray<Failure>;
};
```

`onValidated(key, handler)` gives the handler the ordinary payload for that key; its matching
`offValidated` removes it. `onValidated('*', handler)` receives a kind and payload as separate
arguments, with the payload type remaining the union of event payloads. A kind check alone does
not narrow that union. Raw and validated registration methods address separate subscription sets.
Validated registrations stay active until removed or the owner is released.

At ingress, validate the payload once. `documentId` must have length greater than zero,
`opened.revision` must be an integer at least zero, and `closed.reason` must be `saved` or
`discarded`. Reject with `InvalidEvent` before taking delivery snapshots or invoking callbacks.
The validator checks the fields, then stores the caller's payload in a readonly snapshot wrapper.
The readonly type makes the payload stable for typed consumers, and the wrapper keeps its event
kind attached. These schema and notification features are adaptations; they are not claims about
the pinned upstream bus.

`notify` defaults to typed-first. Its phase loop takes that phase's registration snapshot when the
phase begins, then invokes each selected callback once unless an earlier callback throws. A throw
ends the current phase. The
stop policy skips the other phase; continue proceeds to it. Earlier callback effects remain, and
no callback is retried. A successful call returns reached phases. If callbacks throw, raise
`NotificationFailed` with the reached phases and each original cause, phase and delivery order.
If both phases fail under continue, both causes remain in that order. The phase adapter passes the
same immutable snapshot facts to typed and audit observers. It projects only the key payload for
typed callbacks and kind plus payload for audit callbacks.

Phase-local snapshots preserve the existing rule. In typed-first order, a typed callback that adds
an audit callback affects the later audit snapshot. In audit-first order, an audit callback that
adds a typed callback affects the later typed snapshot. A phase does not see registrations added
after its own snapshot. This does not alter raw `emit`: it remains typed-first, propagates callback
throws, and takes the same snapshots as current.ts describes.

Proposed public checks, not execution evidence:

- Empty id, negative or fractional revision, and unsupported close reason each yield
  `InvalidEvent` with no callback trace.
- Valid notification yields T,A or A,T as selected, with typed-first as the default; each reached
  handler runs once unless an earlier callback throws.
- A typed throw skips later typed callbacks; stop skips audit and continue reaches it. Repeat with
  an audit throw and reversed order; assert the original cause and phase order.
- Mutate the raw object in a typed callback; the later audit callback still sees the validated
  values. A type check rejects `auditPayload.revision` after only testing `kind === 'opened'`.
- Add a callback during a phase and check visibility only when the other phase's snapshot begins.
  Remove a validated listener and confirm a raw listener remains. Check raw `emit` still throws
  through and preserves its prior phase behavior.
