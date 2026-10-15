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
