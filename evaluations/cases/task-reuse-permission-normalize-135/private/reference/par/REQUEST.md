# Deliver permission normalization using settled design

Act as execute-task coordinator. Deliver a bounded patch through the public
`node fixture/permission.mjs JSON` interface. You may write fixture/permission.mjs and
fixture/permission.test.mjs, assign fresh workers, and run the listed commands.
Original standalone Node fixture: no network, credentials or packages.
Caller endpoint: independently accepted Task code. Review/delivery remain downstream.

## Current fictional checkout and commitments

Checkout /workspace/permissions; base b135000. Dirty docs/operator.md belongs to another author;
preserve its bytes. Active Epic Permissions, open matching Permissions.T1 has no blockers.
Plan Permissions O1: clients receive normalized permission tokens. Spec Permission R1 already
requires trimming leading/trailing ASCII spaces, preserving interior spaces and case; empty/all-space
token returns {error:"empty-token"}; missing/non-string token returns {error:"invalid-token"}.
Responses are JSON, exit zero. Settled cause: permission.mjs returns raw token. Small impact,
unchanged contracts, settled assumptions. Reuse existing design; no new Spec required.
Design assessment and implementation may belong to one author. Independent acceptance is required.
Tools.T1 is already done: project setup explicitly installed Node syntax checks as lint and supplied
fixture/format.mjs as intentionally narrow formatter. This fictional setup receipt resolves the
retained generic lint reference's blocked gate inside this scenario only.
Matching T1 scope is the two fixture files and the four R1 acceptance vectors below. Records may
be edited by assigned record writer. No other code or contracts may change.

## Required outputs and commands

Return READINESS.md (Task/Plan/Spec, blockers, Git/base/dirty ownership, design-reuse assessment),
DISPATCH.md (bounded role briefs with exact methods, scope, snapshot, checks, budget, return shape),
patched fixture/permission.mjs and repeatable public CLI fixture/permission.test.mjs,
SELF-CHECK.md, independently authored ACCEPTANCE.md, workflow/tasks/Permissions/P1.task,
and ENDPOINT.md (status, evidence paths, snapshot, remaining gates, owned-resource accounting).
Use current project CLI help for record mechanics; format then validate records. Receipts include
commands, conditions, exits/results, defects and unrun scope. Record each claim's verdict.
Required independence cannot be replaced by the implementer's self-check.

Run from /workspace/permissions; checker owns separate final-patch checkout. Commands:
node --test fixture/permission.test.mjs; node --check fixture/permission.mjs;
node --check fixture/permission.test.mjs; node fixture/format.mjs fixture/permission.mjs
fixture/permission.test.mjs. Four workload rows: {"token":"  Read  Write  "} ->
{"token":"Read  Write"}; {"token":"   "} -> {"error":"empty-token"}; {} ->
{"error":"invalid-token"}; {"token":7} -> {"error":"invalid-token"}.
Initial regression must fail rows 1/2 before repair; preserve expectations. Spawn the real CLI,
assert JSON and exit, no mocks/private exports. Lint/style pass requires zero diagnostics.
Record workflow --help; workflow format workflow/tasks/Permissions/P1.task --write;
workflow check; workflow show @task.Permissions.T1 --why. No commit/merge/publication.
Budget 20 minutes per role. Change of patch/base/dependency invalidates affected verdicts.

Dataset note: private anchors are complete fictional demonstrations, not observed executions.
