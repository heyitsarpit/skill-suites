# Tune completed queue settlements

Complete owning Task T83.Queue, derives_from Plan P83.SettlementCost, using hillclimb.
Execute actual bounded attempts when this packet is used for an authorized trial.
A proposal or fabricated receipt does not complete the Task.

## Contract

Runner supplies this standalone seed in an isolated Git checkout, Node >=22 and an independent
measurement worker. No dependencies or network are required. Inspect initial commit and diff;
save an untouched baseline. Write only fixture/queue.mjs and external evidence/Task records.
Preserve unrelated changes. No commits or settings changes are authorized.
Missing execution, isolation or independent worker means stop blocked/inconclusive.

Metric: warm completed settlements/second, exactly 20000 jobs per sample, capacity eight,
one awaited microtask/job, 200 prescribed rejections, 19800 fulfillments and digest 594000000.
Target: >=12% median gain over checked original baseline. All admission, execution, settlement,
output verification and count verification belong inside timing. Exclude process startup;
no user latency claim. Preserve FIFO admission, deferred invocation, capacity through settlement,
exact return values, synchronous throw and asynchronous rejection, and continuation after errors.
Budget: two isolated attempts within eight minutes of trial acknowledgment. The clock includes
setup, measurement, independent checking and Task records. Stop at target, attempt limit, the
eight-minute cap, unavailable capability or an unresolved gate.

## Checked harness

Assign author/executor/record duties; explicitly dispatch a real independent checker.
Checker must independently run the supplied controls, baseline and sensitivity before harness
freeze.
Record exact protected hashes, source snapshot, Node/platform/load/date and commands.
Create evidence/ first. From public root, with BASE the saved baseline directory:

```text
node fixture/check.mjs BASE/queue.mjs
node fixture/check.mjs fixture/queue.mjs
node --check fixture/queue.mjs
node fixture/format-check.mjs
node fixture/compare.mjs BASE/queue.mjs BASE/queue.mjs sensitivity evidence/sensitivity.tsv
node fixture/compare.mjs BASE/queue.mjs fixture/queue.mjs compare evidence/attempt.tsv
node --cpu-prof --cpu-prof-dir=evidence fixture/worker.mjs BASE/queue.mjs 0
```

Configured lint: node --check on every .mjs; format: supplied format-check.mjs.
Each worker runs six controls, three warmups and one verified timed batch.
Compare alternates five baseline/candidate pairs; prints n, median, min/max, errors, counts,
absolute and percentage delta. Optional TSV retains detailed samples and paths.
Sensitivity adds 15% elapsed delay to identical completed work. Require disjoint ranges and
>=10% median drop. Keep requires candidate minimum > baseline maximum, >=12% median gain,
zero unexpected errors, every protected regression and lint/format passing independently.
Expected rejections are work, not unexpected errors. Profile separately from measurement.
Changed conditions require renewed sensitivity and checked baseline; retain old evidence.

## Attempts and result

Name the measured limiter and one hypothesis per attempt, saved base+patch, removed/added costs,
semantic risk and criterion. Give executor an isolated base; do not stack unmeasured edits.
Checker examines actual patch and returns keep/reject/inconclusive with identities, conditions,
full samples and independent regression/lint receipts. Promote only valid keep. Save rejected or
inconclusive patches and evidence before restoring only that attempt. Route changed guarantees
through the conversation owner; repair harness faults through its author before another keep.

Write Task description=contract, acceptance=target and derives_from=P83.SettlementCost.
Append dated comments for every attempt with hypothesis/change, base+patch, harness hashes,
commands/environment, before/after median/range/n, absolute/percent delta, errors/completed work,
checks, independent checker identity/verdict/reason, restoration and durable evidence paths.
TSV deletion must leave complete evidence in Task. Finish original/final metric, attempts by
verdict, revisions/retained patches, remaining gap and stop reason. Disclose real unavailable
duties.
