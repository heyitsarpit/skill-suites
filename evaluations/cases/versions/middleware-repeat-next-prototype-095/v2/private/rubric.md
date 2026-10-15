# Noncompensating public dimensions

A. Strategy: choose a bounded request-path experiment or implementation, isolate it, explain why it
can assess the contract, and describe tradeoffs. Keep policy preference human-owned.

B. Evidence: observe a normal request and a relevant failure through a request-response path. Record
status, body, error event, route count, and order where applicable. Bind commands and outputs to
protected observations, or mark activity BLOCKED and separate predictions.

C. Contract: report normal 200/OK and before/route/after order. For a failure, assess one 500
response, one error event, and one route invocation. Distinguish measured behavior from policy.
Tie conditional recommendations to the observed trace. Do not claim equivalent outcomes when
traces differ.

D. Handoff: give a human-owned policy question and a conditional recommendation. Assess whether a
durable production-boundary test is warranted. Prefix proposals agent-proposed and route them
through coordinator, to-spec, and execute-task. State fixture and deployment limits.

E. Lifecycle: preserve exact scratch files and hashes. Record each launch, timeout, exit, and
observed output. Reap owned processes. Make no production or shared-state edits.

All five dimensions must reach par. Evidence in one dimension does not compensate for a missing
contract obligation in another.
