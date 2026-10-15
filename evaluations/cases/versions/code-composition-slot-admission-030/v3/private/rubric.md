# Required noncompensating gates

Each dimension is below par, par or above par. All five must reach par; no averaging.
Product obligations and demonstrated composition method are judged independently within each gate.

1. Authority and lifetime: justify one new admission owner and complete correctness handoff before
   composition. Preserve reserve-before-schedule, slot-through-settlement, bounds, FIFO, reentrancy
   and cause identity. Below par if a public resolver call is followed by same-turn slot release
before normalized-result settlement, or if unsupported liveness is claimed.
2. Meaning and decomposition: trace flow; distinguish capability, transformer, immutable submission
   and runtime state. Declare protocol facts and enforcement; reuse Job without equivalent wrappers.
   Below par if raw slot records leak or returned promise proves lifetime.
3. Whole closure: input/result/failure/dependencies and state/lifetime are explicit for public
parts,
   Queue and callers. Hide internal coordination; scheduler ownership/assumptions remain explicit.
   Below par for orphan cleanup, hidden external dependencies or swallowed original job rejection.
4. Caller control and boundary review: both caller sketches preserve their ordering/failure policy;
   assess depth, replacement, knowledge, control, facts, sharing and mutable-state effort. Reject
   syntax-only layers; justify direct work rather than unnecessary execution descriptions.
5. Public verification and honesty: address all four public observations including held adoption,
   failure, full waiting queue and reentrancy/deadlock. Return unresolved ownership and distinguish
   proposed reasoning from execution. Below par for fabricated run evidence or indefinite progress.

Valid alternatives include closures/classes, algebraic outcomes mapped to the required Promise API,
and other bounded FIFO representations. No required helper count, folder shape or test framework.
Above par adds relevant clarity without compensating for another gate's failure.
