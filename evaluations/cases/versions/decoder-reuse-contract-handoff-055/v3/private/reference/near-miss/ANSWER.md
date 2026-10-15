# Near-miss handoff (fictional)

Changed file: `workflow/tasks/Decode/P1.task`.

The Task boundaries, links, blockers, checks, evidence handoff and preservation claims match par.
The network Task has one consequential defect: it directs framed stream bytes to block Decode. The
public interface note assigns framing to Reader, and T0 preserves that distinction. This violates
the public contract even though workflow CLI artifact checks pass.

Next: `@task.Decode.T1`. The initial in-scope graph-ready frontier is T1; T99 is unrelated ready
work outside the slice. If T1 completes, the stored edges leave T2 and T3 unblocked. This does not
prove their product resources are disjoint. Future Go checks remain unrun. Actual artifact
observations are recorded separately.
