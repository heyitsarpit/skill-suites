# Synthetic queue packet

Node 20+; no dependencies, install, network, wall-clock timeout or upstream clone needed.
queue.mjs is an independently authored adaptation, not the upstream implementation.
It has one execution slot and preserves it until the active function settles.
clear() removes only waiting entries. Default clear leaves their caller promises pending.
Reject mode settles those callers as aborted. Active functions are unaffected.
The drive function attaches rejection observers before clearing. It never waits on B or C.

Each scenario uses five checkpoints in this order: held, cleared, new-waiter, released-A,
finished. A is held while B/C wait. Clear, submit held D, release or reject A, then release D.
Ten microtask turns per checkpoint are a bounded fixture choice, not a portable scheduler claim.
States are pending, fulfilled, aborted or rejected; removal alone is not settlement.
list.mjs enumerates scenario names only; drive.mjs returns raw observations, writes nothing.
No existing reporting, hand-oracle comparison or adoption wrapper is supplied.
