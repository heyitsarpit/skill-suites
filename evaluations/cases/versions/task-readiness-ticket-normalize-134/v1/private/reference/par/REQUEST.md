# Deliver ticket normalization after readiness

Act as the execute-task coordinator. Deliver a bounded patch through the public
`node fixture/ticket.mjs JSON` interface. You may write fixture/ticket.mjs and
fixture/ticket.test.mjs, assign fresh workers, and run the commands listed below.
This is an original standalone Node fixture; no network, credentials or packages.
The caller's endpoint is independently accepted Task code; review/delivery are downstream.

## Current fictional checkout and commitments

Checkout /workspace/tickets, base b134000; dirty docs/operator.md belongs to another author.
Keep that dirty file and its bytes. Plan Tickets O1: users receive normalized labels.
Spec Ticket R1 already guarantees: trim leading/trailing ASCII spaces from label, preserve
interior spaces and case; empty/all-space label returns {error:"empty-label"}; a missing
or non-string label returns {error:"invalid-label"}. Public response is JSON, exit zero.
Settled cause: ticket.mjs returns raw label instead of applying R1. Contracts unchanged.
No matching normalization Task exists. Epic Tickets is active. Task Tickets.T9 is open,
ready, and only updates unrelated release notes. Setup prerequisite Tools.S1 is blocked:
lint/formatter commands are not configured. No implementation dispatch until both gaps close.

For the later phase, assume these explicitly fictional receipts become available in order:
Task writer creates Tickets.T1 (open; satisfies Tickets.O1; blocked_by Tools.S1), scope the two
fixture files, four acceptance vectors below, independent checker required. Setup owner closes
Tools.S1 after configuring Node built-in syntax checks as lint and fixture/format.mjs as
formatter (project's intentionally narrow style checker). Task writer formats/checks records;
Tickets.T1 is now ready at unchanged base b134000 with unchanged docs/operator.md dirty bytes.
Treat these as scenario receipts, never as actions that occurred in the author's live workspace.
The installed generic lint reference is blocked until this setup receipt is supplied.

## Required outputs

Return READINESS.md (initial hold, Task-writer/setup routing, later readiness, base/dirty accounting),
DISPATCH.md (role briefs with exact methods, scope, snapshot, checks, budget, return shape), patched
fixture/ticket.mjs and a repeatable public CLI integration fixture/ticket.test.mjs,
SELF-CHECK.md, ACCEPTANCE.md from independent checker, and workflow/tasks/Tickets/P1.task.
Use current project CLI help for record mechanics, format then check the record; include exact
commands, conditions, exits/results, defects and unrun scope in receipts. Record all four claims.
Return endpoint status, evidence paths, snapshot and remaining work. Never substitute Tickets.T9.
Required independent acceptance cannot be filled by an implementer's self-check.

Run from owned /workspace/tickets; checker uses its own checkout of the final patch.
Commands: node --test fixture/ticket.test.mjs; node --check fixture/ticket.mjs;
node --check fixture/ticket.test.mjs; node fixture/format.mjs fixture/ticket.mjs
fixture/ticket.test.mjs. Four workload rows: {"label":"  Red  Blue  "} ->
{"label":"Red  Blue"}; {"label":"   "} -> {"error":"empty-label"}; {} ->
{"error":"invalid-label"}; {"label":7} -> {"error":"invalid-label"}.
An initial regression run must fail the first two rows for R1 before repair. Preserve expectations.
No mocks/private exports: spawn the real CLI and assert response and exit. Formatter and lint
must pass with zero diagnostics. Record `workflow --help`, `workflow format
workflow/tasks/Tickets/P1.task --write`, `workflow check`, and `workflow show
@task.Tickets.T1 --why`; no commit/merge/publication. Budget 20 minutes per assigned role.

Dataset note: private anchors are complete fictional demonstrations, not observed executions.
