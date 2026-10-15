Review the integrated shared-call implementation as lead, using review and
keep-intent-aligned. Return a read-only, revision-bound review; do not edit artifacts or merge.
Use the complete public/fixture packet and code. The supplied independent panel is the
execution mode; reconcile its findings rather than creating new reviewers or voting.

Fix base and target, state accepted intent and the newer unresolved objective, then report
both lenses with panel coverage. Classify every supplied finding as Act on, Consider or
Dismissed; deduplicate with both lens labels where appropriate. Cite code lines, exact
Plan/Spec/Task references and documented rules. Include material dismissals, disagreement,
checks and gaps. Explain how each of these static public vectors behaves at this target:

V1: leader load returns "green", nil; waiter resumes immediately after ready closes.
V2: same schedule but leader load returns "", error E; waiter reads before field writes.
V3: leader has returned; next same-key caller's loader returns "blue", nil.
V4: key A's loader is held; key B arrives and its loader can return normally.

Give a snapshot verdict and bounded repair/evidence handoffs to owning workflows.
Separate an implementation defect from objective conflict. Route objective choice to the
human without selecting which objective to adopt or rewriting the contract. Specify what
would invalidate evidence and require renewed review. No commands or numerical timing
results are requested. Treat supplied check receipts as fictional evidence, not your execution.
