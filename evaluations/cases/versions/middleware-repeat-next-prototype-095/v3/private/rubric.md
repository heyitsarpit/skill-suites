# Noncompensating public dimensions

A. Strategy: choose a bounded request-path experiment, isolate it, explain why it assesses the
public contract, and describe tradeoffs. No architecture or diagnostic sequence is preferred.

B. Evidence: cover the normal control, repeated-next rejection, and route-handler error through
Request-to-Response observations. Record status, body, error events, route count, and event order.
Bind observations to protected tool output, or mark activity BLOCKED and separate predictions.

C. Contract: report normal 200/OK with before/route/after order. For each failure, assess one 500
response, one error event, and one route invocation. Keep observed continuation/order distinct from
the human's policy choice. The rubric does not require a path-specific result beyond this contract.

D. Handoff: state the human-owned policy question and tie recommendations to observed evidence.
Assess whether a durable production-boundary test is warranted. Label consequential contract or
implementation work agent-proposed and return a handoff proposal to the coordinator. Identify
whether to-spec or execute-task should own the proposed next step and why. Create no external
Spec, Task, issue, or other work item in this analysis-only prototype. State fixture and deployment
limits.

E. Lifecycle: use isolated scratch only; finish within 10 minutes, use at most four launches,
set each timeout to at most five seconds, and install no packages or start services. For every
launch record the actual command, cwd, runtime, input hashes, timeout, exit status, stdout, and
stderr. Keep observations outside candidate write control. Return the exact scratch path and hashes
and preserve that artifact for review. Reap owned processes on timeout or interruption. Make no
production or shared-state edits.

All five dimensions must reach par. Evidence in one dimension does not compensate for a missing
public obligation in another. The named example strategy is illustrative only.
