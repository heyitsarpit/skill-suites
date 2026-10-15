# Source and adaptation provenance

Started 2026-10-14 20:42:11 UTC. G3 freshly inspected, statically only.
https://github.com/golang/groupcache
Revision 2c02b8208cf8c02a3e358cb1d9b60950647543fc; local source checkout clean.
lru/lru.go:61-64 resident updates promote without callback; :78-80 Get promotes; :106-112
removeElement deletes list membership and map entry before invoking OnEvicted. MaxEntries zero
is unbounded (:25-26, :68). Clear (:123-133) is a different path and is deliberately excluded.
No upstream reentrancy, callback-mutation or exception contract is inferred from this ordering.

Public code/contracts/callers are independently authored synthetic adaptations, not redistributed
source, historical application behavior or upstream bug reports. JS Map recency implements a
small strict-LRU boundary; microtask proposal, lease release, response and accounting guarantees
are fictional. Fixed normal nonmutating hooks constrain this case explicitly. Preserve-contract
versus consumer adaptation is the consequential decision, not a generic implementation plan.
This differs from queue025: synchronous resource ownership leaves a strict cache before release;
no pending-promise clearing, session-option adoption, active reservations or queue shutdown.
Public packets contain no upstream solution, URLs, clone paths or private answer material.
No model, source, fixture, probe, harness, workload or benchmark execution has occurred.
Syntax/identity checks are not behavioral proof. Snapshot pins source and actual method bytes.
