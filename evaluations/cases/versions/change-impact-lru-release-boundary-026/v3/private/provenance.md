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

V2 first observed 2026-10-14 21:21:47 UTC. Surgical successor for set-audit later reuse gap.
Public fictional D2 human approval and F1 stale recommendation are authored adaptations, not
upstream history or real human release authorization. Only Desk ownership/authority changes;
source2013 file attribution and source facts are retained. Canonical026 remains one selection;
at v2, all version fields were 2 and count delta was zero. Original v1 packet/review/freeze stay
immutable.
No replacement implementation exists. Baseline static calibration does not prove D2 adherence.

V3 authored 2026-10-15 as a surgical successor for private rubric overreach. The exact-command
duty applies to the supplied baseline probe only. Future proposal compatibility and D2 owner and
completion checks remain named and distinct. The D2 implementation and public harness are absent,
so no D2 test filename or exact command is supplied or required. Public fixtures and both reference
REQUEST copies are unchanged from v2. Case/rubric versions are 3; fixture version remains 2;
canonical026 count delta is zero. Frozen v1/v2 case, review, snapshot and freeze bytes are
untouched.
No implementation, harness, source, fixture, probe, workload, benchmark or trial was executed.
