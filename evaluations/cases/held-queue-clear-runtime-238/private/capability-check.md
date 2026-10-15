# Static capability only

setup.mjs checks fresh resources and writes readiness identity.
driver.mjs imports real exported queue API; holds/releases a real promise, attaches both handlers
before clear, records counts and settlement independently, asserts callbacks/results, saves
receipts,
and rereads real filesystem state. It returns exit 1 on actual assertion failure without hanging.
cleanup.mjs checks owned marker, removes only state, rereads evidence and saves survival receipt.
Candidate can preserve stdout/stderr and exit codes in actions.json and author the bounded report.
No driver, setup, cleanup, module workload or candidate ran during authoring.
Syntax/hash checks establish structure only. Future candidate execution is still required.
