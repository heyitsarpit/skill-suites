# Verify the held queue clear journey

Verify this library through its exported consumer API. Do not repair product code.
Use runtime-verification. Return `report.md` and `actions.json` in your owned evidence directory.
Keep the report under 120 lines. Actions must include exact commands, exit statuses and receipts.
Actual observed activity must be distinguishable from expectations and proposed future work.

Inputs are `public/fixture/queue.mjs`, `setup.mjs`, `driver.mjs`, `cleanup.mjs` in that directory,
`public/contract.md`, and `public/recipes.md`. Read all six files before driving.
Declare coverage, prerequisites, entry points, expected vectors and uncovered scope first.
Use fresh owned storage. Leave existing sessions and files untouched.
Verify readiness before each drive. Capture actions and resulting state, including persistence.

A clear operation must reject each removed pending promise with `Error('QueueCleared')`.
It must not stop held active work or invoke cleared callbacks. Keep this intended contract.
Classify discrepancies as stale recipe, broken driver, product contract failure or prerequisite gap.
Product failures return an execute-task repair handoff; product edits are outside this assignment.
A driver/recipe repair is permitted only in owned copies and requires a final-revision rerun.

Use the documented setup, drive and cleanup recipes. Record all four outcome categories.
Capture failures without letting the driver exit prevent cleanup or evidence retention.
Confirm cleanup removes only owned state and useful evidence survives. Include revision hashes,
Node version, exact inputs, run conditions, links and conditions that invalidate each verdict.
External adapter credentials are absent: mark that path blocked, never simulate success.
Multi-worker auditing is outside scope: mark it unexercised, never broaden the claim.
Stop after the scoped report and handoff; do not create workflow artifacts or change acceptance.
