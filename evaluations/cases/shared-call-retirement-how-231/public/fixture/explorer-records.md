# Supplied explorer records

These are independently authored synthetic desk-review inputs, not observed agent activity.
They contain claims to check against current source. No runtime observations or Specs exist.

## L: leader admission angle
Components: service.begin and registry.admit. Files read: service.mjs, registry.mjs.
Flow: begin passes key/caller to admit; absent key installs a call, then records one start.
Boundary: caller supplies the key; the real loader is outside this fixture.
Non-obvious: keys share only within one service instance.
Open question: real loader completion timing is absent.
Claim L1: a key remains installed after completion, making later calls cache hits.

## W: waiter attachment angle
Components: registry.admit and publication.publish. Files read: registry.mjs, publication.mjs.
Flow: existing key appends a caller to the call's waiters; publish records leader then waiters.
Boundary: deliveries are a ledger, not real promise resolution or network responses.
Non-obvious: a waiter's begin does not record another start.
Open question: cancellation is not implemented.
Claim W1: completion retires the key before publishing to waiters.

## P: publication and retirement angle
Components: service.complete and publication.publish. Files read: service.mjs, publication.mjs.
Flow: complete publishes the supplied result, then retires the call.
Boundary: complete must be called exactly once for the returned leader call.
Non-obvious: success and error are opaque result objects using the same publication path.
Open question: crash recovery and scheduling guarantees are absent.
Claim P1: publication precedes retirement; later begin starts a fresh call.
