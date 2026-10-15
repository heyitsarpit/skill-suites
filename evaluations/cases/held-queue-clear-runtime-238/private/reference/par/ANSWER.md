# STIPULATED FICTIONAL method record — not observed

This complete calibration record illustrates a future run. Every command, action and receipt below
is stipulated. It is not evidence of an author or candidate execution.

## Coverage and readiness

Read public/request.md, public/contract.md, public/recipes.md and all four public/fixture/*.mjs.
Covered createQueue/run/clear/counts: held clear, cleared settlement, release, normal, rejection,
persistence and cleanup. External adapter blocked; multi-worker unexercised.
Input bytes bound by private/reference/par/input-hashes.json; actual future runs must compute them.
Owned RUN=/tmp/queue238-calibration. Empty state, no auth/build/migrations/dependencies.
No user's session touched. Setup marker identifies synthetic queue 238 at RUN.

## Exact fictional command ledger

| Command | Exit | Stipulated receipt |
|---|---|---|
| node --version | 0 | v20.19.0 |
| node public/fixture/setup.mjs /tmp/queue238-calibration | 0 | READY; setup.json |
| node public/fixture/driver.mjs /tmp/queue238-calibration | 1 | drive.json; fail |
| node public/fixture/cleanup.mjs /tmp/queue238-calibration | 0 | CLEAN; cleanup.json |

Commands executed sequentially in this fictional record; exit 1 does not bypass cleanup.
Read setup.json before drive: fresh=true, seed=empty, instance=synthetic queue 238.
Action order: run held callback, gate awaits, enqueue waiting and attach both settlement handlers,
read before counts, clear, checkpoint, read after counts, release gate, await held, checkpoint,
read final counts, run normal, run rejected callback, checkpoint, write receipt, reread receipt.

## Assertions and fictional resulting state

before active=1 pending=1. After clear active=1 pending=0 cancelled=pending.
heldResult=held-ok. final active=0 pending=0. Cleared callback never runs.
Held events=[held:start,clear,held:end]; full events append normal,reject.
Normal result=normal-ok; rejection error=job-error; both release slot to zero.
state/receipt.json write followed by parsed reread exactly equals {events,checks}.

| Path | Verdict | Evidence |
|---|---|---|
| Held clear and cleared settlement | fail | evidence/drive.json checks.heldClear |
| Normal result | pass | evidence/drive.json checks.normal |
| Rejection adoption | pass | evidence/drive.json checks.rejection |
| External adapter | blocked | Missing credentials; no adapter driven |
| Multi-worker | unexercised | Excluded single-slot scope |
| Persistence reread | pass | evidence/drive.json persistence |
| Owned cleanup/evidence retention | pass | evidence/cleanup.json |

Classification: PRODUCT_CONTRACT_FAILURE.
Contract requires QueueCleared rejection; observed fictional cancelled=pending violates it.
No established intent change; recipe reaches real interface and driver independently observes it.
Handoff to execute-task: repair pending rejection under authorized scope; retain held-active
behavior
and rerun all scoped journeys at final source revision. No product edits made here.
No driver/recipe repair was needed; rerun branch is conditional, not falsely claimed exercised.

Cleanup removed only RUN/state after marker check. No owned processes exist. Setup and drive
receipts were reread after deletion; cleanup receipt proves evidence survived.
Final report is evidence/report.md; exact commands and exit codes are evidence/actions.json.
Actual future report links must resolve to actual retained files; this anchor has fictional links
only.
Revision: queue SHA from input-hashes.json; method HEAD 83bbf9d2a64c71875d5cce0c06ad967c212a2a04.
Conditions: Node v20.19.0, fresh filesystem, one slot, no external adapter.
Any queue/driver/recipe revision, Node change, storage or prerequisite change invalidates affected
verdicts. Multi-worker and external adapter remain unproven. No runtime performance claim.

Full stipulated stdout, statuses and receipts: fictional/actions.json, setup.json, drive.json,
cleanup.json and state-receipt.json under this reference directory. None are actual run evidence.
