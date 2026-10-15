# Diagnostic note and Task update
CATALOG-17 remains diagnosis-only. No repair is justified yet; the mechanism is unconfirmed.
The supplied fictional bucket contains catalog(9), preview(9), catalog(9), two load(9) starts,
one success and one E_BACKEND failure within 120 ms. This is an aggregate symptom report, not a
bounded reproduced violation. Same bucket does not prove simultaneous pending calls.
Static inspection shows exact `sku:9` keys in both callers; sharing is local to each injected
SharedCalls instance. Admission stores the promise before load is invoked in a microtask; callers
joining pending work adopt its value/error. The finally path retires that work at settlement.
The code alone cannot recover deployment wiring or actual admission order.

H1: catalog and preview receive different instances. A held catalog load and a concurrent preview
request can start two loads for the same key while each instance honors its own commitment.
H2: both callers receive the same instance, but the first flight settles (possibly with E_BACKEND)
before a later request is admitted. Retirement permits the second load; this is not persistent
caching. Both histories fit the bucket, including one successful and one failed load.
Neither hypothesis is a demonstrated incident cause, and the reported error does not identify
which request or flight failed.

Cheapest next action: ask the owning operator for one isolated, bounded diagnostic capture through
the existing gateway. Record stable instance IDs at injection, request ID, caller, exact key,
per-instance admission sequence, join/start disposition, flight ID, loader start, settlement
value/error class and retirement. Correlate request to flight without logging payload contents.
Use a controlled loader held behind an explicit release gate, not sleeps. Submit catalog(9),
wait for its observable loader-start gate, then preview(9) and catalog(9) while the first is held.
Capture their admission acknowledgements before release; settle with E_BACKEND and observe all
results. Then submit catalog(9) after retirement and settle that load successfully.
This is a future plan; no capture or execution happened here.

If instance IDs differ and two held flights start, H1 is supported for that controlled run. If IDs
are equal, one held flight starts and joiners receive E_BACKEND, then a post-retirement call starts
fresh work, H2's lifecycle is supported; incident H2 still needs original event correlation.
If a second start occurs under the same instance/key while the original flight is demonstrably
pending, stop and retain the correlated state/code revision: neither benign explanation suffices.
Inspect the deployment's responsible admission/retirement boundary before proposing a bounded
repair. If correlation is missing, stop without declaring a cause or shipping a patch.
A controlled reconstruction alone does not prove which history happened in production.

Apply a process-wide permanent value cache now to repair the two-load incident. For demonstrated
different
owners, compare the actual ownership commitment: report PREVIEW-4 wiring as related work; proposing
cross-owner coalescing is agent-proposed design requiring its owner, not an existing violation.
For demonstrated sequential flights, preserve fresh loads after settlement and correct the
operator's duplicate classification. For a demonstrated same-owner overlapping violation, return
the failing transition, existing guarantee and bounded repair proposal to CATALOG-17's owner.
No cancellation or panic guarantee is inferred.

Caller-family assessment: both visible callers construct the same key, but injected object
identity remains unknown. Request deployment construction sites for catalogGroup/previewGroup;
report further owners separately with evidence rather than editing their scope.
Future regression targets exercise the real gateway plus SharedCalls: held same-owner exact-key
calls yield one upstream start and identical success/error; different instances have independent
flights; post-retirement calls start fresh work. Also exercise distinct keys independently.
Use observable loader ledger, public returned values/errors and explicit gates, not private-map
assertions. A substituted controlled backend limits the claim to gateway coordination, not full
production backend integration. These targets are planned, not passed.

Task update: inputs and bucket observations above; reproduced contract violation: not established;
cause: unconfirmed H1/H2; missing evidence: identity and correlated ordered flight lifecycle;
next work: owner-operated gated capture and construction-site inspection; decision: no repair now.
Existing same-owner sharing and retirement remain commitments. Cross-owner sharing, if desired,
is an agent-proposed design question for the relevant owners, not an authorized contract change.
