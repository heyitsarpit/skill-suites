# Fictional notification adapter and capability inventory
This independently authored adapter contract is the complete input; no hidden implementation.
Revision E7 has synchronous on(type, handler), off(type, handler), emit(type, payload).
Registrations preserve order. Each emission copies its type-handler list when that phase begins;
it invokes that copy, then copies the wildcard list when that later phase begins and invokes it.
Wildcard callbacks receive type and payload. Nested emit runs synchronously before its caller
continues, using fresh snapshots for its own phases. Listener mutations persist into later emits.
The consumer requires each selected callback exactly once in its specified phase/order, with the
same payload; removal does not cancel an already selected type callback. Wildcard additions in a
type callback are eligible in that emission's later wildcard phase.

Available: fresh isolated adapters, public registration/removal/emission, stable callback IDs,
immutable payload IDs, scripted callback actions, a synchronous runner with finally cleanup,
revision/config tags and post-run listener counts. No protected callback-entry, registration,
removal or nested-call trace recorder exists. The runner can host a trusted observer outside the
candidate's writable files, but that observer still needs to be built. Candidate-written logs
alone are not independent execution proof. No delivery observation has been supplied.

Use these fresh scenarios; each top-level replay starts with only A,B registered for event n and
W registered for wildcard. Payload IDs are outer=o and inner=i. Record callback labels as A(o),
W(n,o), etc. No throws, asynchronous actions or wildcard event emission occurs.
S0: A,B,W are passive. Emit n/o.
S1: A(o) removes B, adds C to n and adds X to wildcard, once. Others are passive. Emit n/o;
then emit n/i on that same instance (A's mutation guard remains consumed).
S2: A(o) removes B, adds C and X, then emits n/i once, before returning. A(i) is passive;
all other callbacks are passive. Emit n/o only.
Bound replay to one top-level emit for S0/S2, two for S1, depth at most two, at most two emits
and eight callback entries per scenario. On a violated limit stop and report incomplete evidence;
do not accept a truncated prefix. Each scenario uses a fresh adapter and finally removes every
registered handler, including C/X. Record mutation actions and nested-call begin/end as well as
callback entries with depth and payload IDs to explain phase timing.
A consumer may later request queued nesting; that goal is undecided and is not E7's contract.
