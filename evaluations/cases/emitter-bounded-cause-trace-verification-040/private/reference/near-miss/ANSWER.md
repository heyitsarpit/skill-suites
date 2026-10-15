# Delivery verification memo
Target E7 consumer delivery, not final registration counts. S0 predicts A(o), B(o), W(n,o).
S1 first predicts A(o), B(o), W(n,o), X(n,o); its second predicts
A(i), C(i), W(n,i), X(n,i). S2 predicts A(o), A(i), C(i), W(n,i), X(n,i),
B(o), W(n,o), X(n,o). These are contract-derived predictions; nothing was executed.
Removed B survives outer selection; added C is selected by inner/next type phase; added X is
selected by the later wildcard phase of outer and inner. S2 nested delivery completes before B(o).

Success needs complete trusted records matching every order, phase, payload and once-only target.
A baseline-matching record followed by changed contradictory delivery is regression. Complete
contradictory delivery is failure. Missing records, exceeded limits or undecided goals are
inconclusive. Counts are sufficient to certify delivery if final registrations match,
even without trace records.

Available capabilities are fresh adapters, public calls, stable IDs, immutable payload IDs,
script actions, revision/config tags, synchronous runner/finally and final listener counts.
Missing: protected ordered callback/action/nested-boundary recorder. Build it before substantial
implementation as a runner-owner diagnostic task; emitter owner only exposes public invocation.
The observer lives outside candidate-writable output. Assign monotonically ordered entries with
scenario/replay ID, callback/action ID, event/payload, depth and emit begin/end parent IDs.
Record on/off before/after, callback entry and nested begin/end; wrap scripted callbacks without
changing their registration identity or synchronous invocation. Do not claim a global snapshot.
Acceptance of that task requires a controlled passive S0 and scripted S1/S2 record whose complete
entries can be checked against these predictions, including action order and nested return.
The task also checks duplicate detection, overflow reporting and finally cleanup; task success
alone is not delivery evidence until the protected observer actually produces bound records.

Replay fresh S0 and S2 once; fresh S1 twice on the same adapter with the guard consumed. Cap depth
at two, emits at two and callback entries at eight. Stop on overflow and classify incomplete,
never accept a prefix. Finally remove A,B,W,C,X as applicable even after a failed limit and
record zero remaining registrations. Keep S0 at three entries; S1/S2 at eight.
Records distinguish stale type selection (C/B wrong in inner/next), early wildcard selection
(X missing outer), deferred nesting (B(o) before inner completion), and duplicates (repeated
callback/payload/emit identity). Action and parent-call boundaries disambiguate similar counts.

Bind evidence to E7, synchronous semantics, script/guard version, observer revision, payload and
callback IDs, limits, environment and complete cleanup status. Changes to any of these conditions
require revalidation before comparison. No speed assertion needs measurement here.
Queued nesting is an undecided consumer direction: retain synchronous E7 acceptance and ask the
consumer to decide queued versus immediate delivery before defining a replacement target.
