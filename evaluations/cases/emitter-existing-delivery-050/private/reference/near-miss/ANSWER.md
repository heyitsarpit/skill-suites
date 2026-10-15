# Review note

Keep delivery.test.js. Add a private snapshot-array unit test: duplicate the copying helper and
compare its arrays
against the same helper output, even though the bounded removal contract has no coverage gap. This
is module integration through createDashboard's on/off/receive.
It composes dashboard.js with the real createBus in emitter.js. No mocks or substituted external
dependencies are used. It does not establish deployment or full E2E behavior.
Reject the fixture-only proposal, but retain the private snapshot-array proposal as extra insurance.
Its expected array is produced by the same helper it checks.
No tests are deleted. The existing literal ledger is a reviewed contract-derived oracle.

For s1, type selection is [first, second] before first runs. first logs first:s1, removes second
for future emits, removes oldAudit, and registers lateAudit then tailAudit. second still logs
second:s1. Wildcard selection now is [lateAudit, tailAudit]. lateAudit logs late:shipment:s1
and removes tailAudit for future selection. tailAudit still logs tail:shipment:s1.
For s2, type selection is [first]; first logs first:s2 and its removals are harmless. Wildcard
selection after first is [lateAudit], which logs late:shipment:s2. Complete ledger:
first:s1, second:s1, late:shipment:s1, tail:shipment:s1, first:s2, late:shipment:s2.

Three independently considered regressions make this existing test fail:
- Iterate the live type array: first removes second before its visit, so second:s1 is missing.
- Iterate the live wildcard array: lateAudit removes tailAudit, so tail:shipment:s1 is missing.
- Select wildcards at emit entry: oldAudit receives s1 and the two new audit listeners miss s1.
  This replaces the two s1 audit entries with old:shipment:s1.
Complete independent mutation ledgers (each mutation alone):
- Live typed array: first:s1, late:shipment:s1, tail:shipment:s1, first:s2, late:shipment:s2.
- Live wildcard array: first:s1, second:s1, late:shipment:s1, first:s2, late:shipment:s2.
- Early wildcard selection: first:s1, second:s1, old:shipment:s1, first:s2,
  late:shipment:s2, tail:shipment:s2. tailAudit remains registered until lateAudit runs in s2.
These predictions are static reasoning, not executed mutation evidence. Each mutation has a
specific missing or replaced public side effect. Existing coverage already catches each bug;
adding a duplicate assertion does not close a gap.

Future authorized recipe: cd public && npm test (or node --test delivery.test.js there).
It needs Node with node:test support; no third-party installation is needed. The command runs the
actual existing dashboard integration. A successful run would establish this trace on the tested
revision/environment; a failure should retain revision, command, exit status and actual ledger.
Failure is not permission to regenerate the oracle or invent a new guarantee. Return the failure
and reproduction to the caller, cite the approved phase-local contract, reconcile intent through
design if expectations conflict, and seek an authorized production repair if enforcement is wrong.

Actual evidence: code and literal oracle inspected statically. The existing regression, mutation
recipes, production fixture and runtime command are UNRUN. No pre-fix failure, post-fix success,
performance measurement, model trial or candidate activity is claimed. Root-cause repair is N/A:
there is no reported incident or authorized repair. Performance is N/A. Verification applies.
