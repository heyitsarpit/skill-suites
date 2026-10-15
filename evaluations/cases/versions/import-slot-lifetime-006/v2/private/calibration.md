# Manual static calibration

Both anchors are complete proposals with identical REQUEST bytes and synchronized prose. Each
statically traces the public controlled A/B probe from the supplied module. Their only consequential
difference releases a returned-promise job at function return in the near miss. No anchor was run.

- Ownership/invariants: Par: owner and bounded exclusive states; Par: same design declarations
- Representation/contracts: Par: complete transitions and contracts; Par: same declared contracts
- Enforcement: Par: waits for settlement before release; Below par: releases after function return
- Probe/diagnosis: Par: traces the rejected gate, stranded reservation and unstarted B; near miss:
  same correct trace and concrete evidence; both address the named attacks
- Verification/progress: Par: public gates, fairness and record bound; Par targets, which would
  expose its bug

Near miss is rejected overall because enforcement is below par. Its correct diagnosis and other
prose do not repair the code shape. Returning a native promise as value lets caller resolution
adopt it, but finish already freed the slot; caller promise lifetime cannot enforce scheduler
lifetime.

Valid alternatives: explicit lifecycle registry; lexical awaited try/finally with preserved outcome;
private FIFO with count or active-record set. All must reserve before invocation, await terminal
outcome, release exactly once, preserve result/error identity, and maintain the public bounds.
No exact union, queue library, full patch, Spec/index, or executed suite is required.
