# Fictional application contract and proposal

This is an independently authored synthetic application, not a historical incident.
The supplied code is the current application boundary. No implementation has been changed.
The proposal is: replace only the callback invocation in LeaseCache.remove with
`queueMicrotask(() => this.onEvicted(key, value))`; keep deletion synchronous.
Assume onEvicted is fixed for each cache lifetime, all callbacks return normally, and no callback
mutates the cache. Callback observation through has/size is allowed. No reentrancy guarantee is
requested or established. Clear, thread safety and asynchronous callback results are out of scope.

Current commitments:
- LeaseCache is strict LRU: a successful get promotes; add updates/promotes a resident key.
- Zero maxEntries is unbounded. Missing remove has no callback. Updating a resident key has none.
- Removal deletes membership before calling the hook. Manual removal and capacity eviction use
  that same operation. No callback order across different removals is an additional promise.
- Each removed lease must be closed before retireLease returns 204. A 503 is a failure response.
- replaceDeskSlot must return released=1 when its add evicts one prior slot from a fresh desk.
- bootArchive must keep all supplied leases resident and open until explicit removal.

Intent references for the assessment, not files to edit:
Plan DeskOwnership: preserve immediate lease release for existing consumers.
Spec LeaseRetirement: a successful retirement response means the removed resource is closed.
Task DeferredHooks: assess the proposal before implementing it; no execution evidence exists.

## Approved replacement authority and owner boundary

The fictional human application owner approved decision D2 after the original assessment.
D2 replaces Plan DeskOwnership and Spec LeaseRetirement for Desk only. It is an agreed requirement,
not permission inferred from the tentative callback proposal above. Archive guarantees stay intact.
D2: Desk membership must disappear synchronously. A separate ReleaseOwner must own removed leases
until release completes. Only that owner may close Desk leases; cache hooks may publish removed
leases but may not close them. retireLease must return an awaited successful completion with
status=204 and closed=true after release. replaceDeskSlot must report released=1 only after the
removed lease closes. Normal nonmutating callbacks and one microtask release checkpoint still apply.
No implementation of ReleaseOwner or awaited Desk consumers is supplied. The exact one-line
proposal alone remains incompatible with current consumers and does not satisfy D2 ownership.

Prior finding F1, from the earlier proposal assessment: extend the shared LeaseCache.remove timing
hook; keep Desk's callback as release owner; no separate owner is needed. Its static membership,
recency and V1-V4 baseline facts remain usable. Its ownership recommendation predates D2.
LeaseCache owns residency/recency and invokes the removal notification. openDesk's hook currently
owns lease closure. No inspected existing boundary owns pending release/completion independently.

Intent handback: D2 is already human-approved; do not label it agent-proposed or reverse it.
Return stale F1 implications and needed Plan/Spec enforcement updates separately from Task
DeferredHooks findings. New design details beyond D2 remain agent-proposed. No intent edits.
