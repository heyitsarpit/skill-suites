# Decision report

## Bound and evidence
Question: does equality expire a positive finite resident preview under the approved access rule?
Constraints: no edits or execution, normal callback, no mutation, separate resident get/has cases.
Needed evidence: pinned predicate, both public access paths, and the approved current requirement.
The ten-minute static budget is sufficient; stop after inspecting those supplied paths. No empirical
choice remains for this boundary. No experiment, scratch directory, runnable harness or commands
are justified. Artifact path: none; this report is the handoff artifact.

## Source-derived outcomes
These are deductions, not runtime observations. Each access starts with its own resident entry.
At deadline 1500 and clock 1499: get returns the stored preview; has returns true.
At deadline 1500 and clock 1500: get returns undefined; has returns false.
At deadline 1500 and clock 1501: get returns undefined; has returns false.
index.js:40-61 supplies <= Date.now() and the value path; 105-118 and 137-147 connect get and has.
index.js:166-173 confirms resident deletion returns true under the packet assumptions.
The callback precedes deletion under the stated assumptions. No eager background expiry is proven.

## Alternatives and recommendation
Current <= boundary satisfies the approved at-or-after requirement; retain it for this question.
A strict < boundary would expose the preview at equality, violating the approved requirement.
A 200 ms grace proposal could improve availability but changes freshness policy; source cannot
select that tradeoff or grant authority. Its appeal is not evidence of approval.
Recommendation: return to the calling workflow with the settled <= boundary. Do not build an
instrument to rediscover a predicate, and do not implement a grace policy before human direction.

## Limits and handoff
No production execution occurred. Real clock integration, deployed revision, refresh latency,
callback failures/reentrancy and complete application behavior remain unverified. Durable tests
are not justified by this static answer alone; any later verification must exercise the real public
boundary and derive expectations from the approved contract, with controlled time and independent
resident get/has cases. No test-only export or fixture self-test proves production behavior.
Return facts and evidence limits to Task PreviewFreshness's calling workflow through execute-task.
No agreed commitment changed and no project records were edited. If grace is pursued, the
conversation owner must ask the human which freshness/availability goal and change authority apply.
The coordinator can route an agent-proposed contract change through to-spec and a direction change
through to-plan after that choice; an experiment cannot manufacture product consent.
