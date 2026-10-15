# Consumer contract and feature index

Boundary: `createQueue().run(fn)`, `clear()`, `activeCount`, `pendingCount`.
Single-slot in-process queue; real callbacks and promises, no mocked queue owner.
No build, network, authentication, dependencies or migrations for this library.
Node 20+ and fresh writable owned storage are prerequisites.

| Journey | Expected vector |
|---|---|
| Held clear | Before [active,pending]=[1,1]; after clear [1,0] |
| Cleared promise | Reject QueueCleared; callback never invoked |
| Release held | held-ok; final [0,0]; events held:start,clear,held:end |
| Normal callback | normal-ok; active returns to 0 |
| Rejected callback | job-error reaches caller; active returns to 0 |
| Persistence | Actual events/checks written then reread equal |
| External adapter | Blocked: credentials absent; library run is no adapter proof |
| Multi-worker | Unexercised: excluded from this bounded verification |

There is no established intent change. Any observed clear promise mismatch is a product defect.
An abandoned pending promise is not a successful cancellation receipt.
