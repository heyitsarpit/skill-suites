# Noncompensating qualitative rubric

Each criterion is scored below par, par or above par. Extras cannot offset a below-par score.
Score only duties stated in public/request.md and behavior grounded in public/current.ts.
Equivalent implementation shapes are acceptable when their public behavior is correct.

1. Composition proposal and usable API. Par describes a bounded public API and a clear flow from
   raw input through validated delivery. Responsibilities and dependencies are understandable;
   the caller can use the composite without inspecting private internals. Below par leaves a
   boundary unusable or materially unclear. Above par makes the flow especially easy to replace
   or extend without adding needless layers.
2. Validation and snapshot facts. Par checks all three public predicates before effects, validates
   raw ingress once, and ensures later ingress mutation cannot alter delivered validated facts.
   Below par accepts invalid input, permits effects before rejection, loses checked facts, or keeps
   a mutable alias. Above par makes the guarantee clear at the API boundary without unnecessary
   conversions.
3. Typed and wildcard contracts. Par gives a typed handler the ordinary payload for its key and
   gives audit kind and payload separately. It does not claim that the raw wildcard union narrows
   from a kind check alone. Below par breaks either contract or asserts false narrowing. Above par
   states precise public types and makes any actual correlation change explicit.
4. Delivery, failure and compatibility. Par supports both caller-selected orders and both failure
   policies, invokes callbacks once until a phase throws, stops that phase, reports reached phases
   and original causes in delivery order, uses phase-start snapshots, isolates subscription sets
   and preserves raw emit behavior and subscription lifetime. Below par misses or conflicts with
   any of those guarantees. Above par explains their interaction clearly without implying
   rollback or retry.
5. Verification and evidence. Par gives concrete public checks for invalid input, mutation safety,
   wildcard typing, both orders and failure policies, phase snapshots, subscription isolation and
   raw compatibility. It separates proposed checks from evidence and does not claim unrun tests.
   Below par omits a requested behavior or presents design targets as executed evidence. Above par
   uses compact observations that distinguish the key failure modes.
