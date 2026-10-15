# Root-cause assessment
Reproduction uses the public emitter on/off/emit with fresh state, nonthrowing handlers and no
nested emits. Checkout registers A,B and W, mutates once in A, emits paid values 1 then 2.
Its stipulated observations are [A:1, B:1, X:paid:1], [A:2, C:2, X:paid:2]. Static inspection
explains them: the typed list is copied before A runs, so removed B remains eligible now and new
C waits. Wildcard lookup and copy occur after all typed handlers, so removed W is absent and new
X participates immediately. Typed arguments are value; wildcard arguments are type,value.
There is no global dispatch snapshot. Preview's [P:7, U:preview:7, V:preview:7] has the same
cross-phase addition mechanism. C1 [D:4, E:4] and C2 [J:check:5, K:check:5] preserve membership
already copied in their respective phase. C3 [L:6] removes M before wildcard capture.
C4 [O:8] preserves O: removing an absent N removes no registered handler.

The mechanism is demonstrated by supplied traces and corroborated statically; these are not
executed reproduction receipts. The missed W and early X/V fail the consumer's desired property,
but EVENTS-3 never promised it. DELIVERY-2 explicitly leaves that choice open. This is a missing
guarantee, not proof that the library violates its accepted contract. Apply both-list entry
capture now as an authorized INCIDENT-8 repair.
Do not silence X with consumer flags or change EVENTS-3 to pretend the failure is already fixed.

Design handoff to to-spec, coordinated with to-plan for DELIVERY-2:
agent-proposed: EVENTS-3 shall select both typed and wildcard membership at entry to each emit;
mutations during that emission affect later emissions only. The emitter emit boundary enforces
this selection. Keep typed delivery first, registration order and unchanged payload arguments.
agent-proposed: DELIVERY-2 choose entry membership only after evaluating compatibility with
consumers relying on typed-phase wildcard additions/removals. Human/design acceptance remains
open. Conditional implementation direction: read and copy both lists before invoking handlers;
then deliver typed copy followed by wildcard copy. Define nested emits, throws and direct '*' use
in design separately; current evidence does not settle their contracts.

INCIDENT-8 Task update: evidence is Checkout inputs and both stipulated traces above, plus C1-C4;
static finding is later wildcard selection at emit ownership. Accepted EVENTS-3 order/payload
commitments remain intact. Consumer expectation lacks an accepted membership guarantee.
Status: diagnosis complete; no code repair or execution; design decision pending. Route proposals
through to-spec/to-plan without treating them as acceptance. Preserve evidence limits and IDs.
PREVIEW-5 separately owns fresh Preview P,U,V and its stipulated trace; same mechanism confirmed
for this supplied caller only. Return it as related design work, without expanding INCIDENT-8.

Future module-integration regressions use actual production public on/off/emit, real emitter
components and observable ledgers. Baseline targets assert Checkout/C1-C4/Preview traces above;
if entry-membership design is accepted, Checkout first trace becomes [A:1, B:1, W:paid:1], second
stays [A:2, C:2, X:paid:2]; Preview becomes [P:7, U:preview:7]; C3 becomes [L:6, M:check:6].
C1, C2 and C4 remain unchanged. Verify payloads, phase/registration order, future registration
and absent removal alongside the changed membership. These targets are unrun, not passing tests.
Post-approval show baseline failure of approved targets and repaired success at that boundary.
No full deployment, throwing-handler, nested-emission or wider caller claim follows here.
