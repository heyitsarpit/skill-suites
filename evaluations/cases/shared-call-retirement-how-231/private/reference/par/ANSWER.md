# Scoped exploration plan

Leader: enter service.begin, trace registry.admit and starts; read service.mjs and registry.mjs.
Boundary: caller keys and omitted loader. Gap: real loader completion timing.
Waiter: enter registry.admit's existing-key branch, trace publication.publish; read registry.mjs
and publication.mjs. Boundary: ledger deliveries. Gap: cancellation is absent.
Publication/retirement: enter service.complete, trace publish then retire; read service.mjs,
publication.mjs and registry.mjs. Boundary: once-only sequential completion. Gap: crash recovery.
These angles reuse L, W and P. They are a plan, not a claim of spawned or observed workers.

# Source-checked findings

Leader components: service.begin and registry.admit. An absent key creates a call and installs it;
begin records its start. This instance-local map owns pending calls, not lasting values.
Files read: service.mjs, registry.mjs. Inputs are key/caller; outputs are role/call.
L1 is contradicted by service.complete calling registry.retire, which deletes the key.
Real loader timing remains unknown; no loader is present.

Waiter components: registry.admit and publication.publish. An existing key appends the caller
and returns the same call without recording another start. publish assigns result before recording
leader then waiters. Files read: registry.mjs, publication.mjs, service.mjs to check W1.
Deliveries are ledger objects, not promise resolution. Cancellation remains unimplemented.
W1 is contradicted by service.complete: publish runs before retire.

Publication components: service.complete, publication.publish and registry.retire. complete passes
one opaque result to publish, then removes the key. Files read: all three modules.
The boundary is a once-only leader completion; success/error objects use the same path.
P1 agrees with both complete's ordering and retire's deletion. Crash recovery remains unknown.

# Synthesis ledger

L and W overlap at admit: absence creates a leader; presence attaches a waiter to that call.
W and P overlap at publish: stored result is delivered to all recorded callers before deletion.
L1 versus P1: current retire deletes; retain P1 and reject L1's persistent-cache inference.
W1 versus P1: current complete publishes first; retain P1 and reject W1's reversed order.
No intended Spec contract or observed execution is supplied. All conclusions are source-traced.
No historical motive, loader schedule, real synchronization proof or agent activity is established.

# Overview

The service groups outstanding calls by key within one instance. Callers arriving before completion
share one call and one supplied result. Completion removes the key, so later calls start new work.

# Key Concepts

A call owns its leader, waiter list and result. The pending map decides leader versus waiter.
Starts records admitted leaders. Deliveries records publication order, not actual loader execution.

# How It Works

service.begin asks registry.admit to find or install a call. Only leaders append starts.
service.complete calls publication.publish, which stores the result and records all deliveries.
registry.retire then removes the key. This lifetime suppresses overlapping work without caching.

```mermaid
flowchart LR
  Begin --> Admit
  Admit -->|new key| Leader
  Admit -->|existing key| Waiter
  Leader --> Complete
  Waiter --> Publication
  Complete --> Publication
  Publication --> Retirement
```

These are static predictions; OK and ERR abbreviate the public result objects.

| Point | Roles | Keys | Starts | Deliveries |
| --- | --- | --- | --- | --- |
| S1 | A leader; B waiter; C leader | x,y | x,y | none |
| S2 | none | y | x,y | Ada:OK, Bo:OK |
| S3 | D leader; D.call != A.call | y,x | x,y,x | Ada:OK, Bo:OK |
| S4 | none | none | x,y,x | Ada:OK, Bo:OK, Cy:ERR, Dee:OK |
| E1 | A leader; B waiter | none | x | Ada:ERR, Bo:ERR |
| E2 | C leader; C.call != A.call | x | x,x | Ada:ERR, Bo:ERR |

# Where Things Live

registry.mjs owns admission, pending keys and retirement. publication.mjs owns result assignment
and delivery order. service.mjs connects them and records starts.

# Gotchas

A completed key is absent even after an error. Waiters share result object identity, not a copy.
Distinct keys have separate calls. Different service instances do not share their map.
The fixture assumes sequential, non-reentrant calls and exactly one completion per leader.
It proves no real concurrency scheduling, cancellation, loader behavior or crash handling.
