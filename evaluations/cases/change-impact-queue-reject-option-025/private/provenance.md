# Source and adaptation provenance

Started 2026-10-14 20:19:23 UTC. Source P1 independently rechecked at authoring time.
https://github.com/sindresorhus/p-limit
Commit a8a6fbec4e0e866d6d779b10889bb4f5567e70eb; local evaluation-sources/p-limit clean.
index.js:3-13 defaults rejectOnClear=false and validates boolean; :77-88 default clears waiting
without settling removed caller promises; true rejects with AbortSignal.abort().reason.
:19-47 active reservation waits for result before release; clearing does not cancel active work.
Fresh HEAD, source bytes and license are bound by external snapshot, not inherited case evidence.

Adaptation: public independently authored queue uses rejectWaiting and QueueCleared, not source
AbortError. Session opt-in proposal, export endpoint 409 commitment and preview busy state are
fictional application requirements, not upstream behavior or reported bugs. Public code is a
simplified separate implementation, not evidence that upstream tests passed. No measurements.
Public probe exercises the supplied queue only. Full app and future proposal remain unproven.
Private upstream implementation, source links, clone paths and answers are excluded publicly.
No private criterion requires a fact absent from public request/code/contract.
Method pins include actual change-impact and exploration/testing dependencies. Bounded assessment
is distinct from build-the-lever: no utility adoption or batch execution is the requested result.
