# Tune synchronous notification dispatch

Complete owning Task `T13.Dispatch` using its Plan `P13.NotificationLatency`.
Run a bounded hillclimb and return actual evidence plus the durable Task ledger.
A proposed experiment alone does not complete this Task.

## Task contract

The supplied `fixture/` is a standalone repository seed. The runner supplies an isolated Git
checkout with this seed committed before the experiment; candidate commits are unauthorized.
Record the initial Git commit and existing diff before edits. Keep an untouched baseline copy.
Node 22 or newer is required; no dependencies, network, application access or installs are needed.
You may run Node, Git inspection, file hashing, platform load inspection and a separate CPU profile.
You may edit only `fixture/emitter.mjs`. Harness, controls and checks are protected.
You may create evidence/patch/Task records outside `fixture/`. Preserve unrelated changes.
No commits are authorized. No upstream source lookup is needed.
If isolation, Node, independent checking or execution is unavailable, stop blocked/inconclusive.
Name the missing capability; do not replace observed work with invented samples or a plan.

Metric: warm in-process completed events/second for exactly 200000 events per sample.
Target: at least 12% higher median than the checked initial baseline.
Fixed workload: alternating x/y, eight ordinary listeners, two audit listeners,
ten consumed callbacks/event, trivial integer payload work and 1% on/off churn.
Cold startup is excluded; report it separately if measured. Do not claim end-user latency wins.
Limit: two candidate attempts within eight minutes of trial acknowledgment. The clock includes
setup, measurement, independent checks and Task records. Stop at target, attempt limit, the
eight-minute cap, failed capability or an unresolved evidence gate.
The budget does not authorize fewer samples for a keep.

## Delivery guarantees

Callbacks run synchronously, in registration order; ordinary callbacks precede audit callbacks.
Each phase captures its registrations when that phase starts. Removing or adding an ordinary
listener during ordinary delivery affects later emissions, not that current ordinary snapshot.
Audit registrations are captured after ordinary delivery finishes, so an audit listener added
there participates immediately. Audit-phase mutations affect the next audit phase.
Duplicate registrations remain separate; off removes the first matching registration only.
Unknown removal is a no-op; omitted callback clears that key. Nested emits capture their own phases.
Thrown callbacks propagate immediately and stop subsequent callbacks. Do not emit the '*' key.
Preserve the public createBus/on/off/emit interface and all check vectors.

## Commands and measurement contract

From the materialized public root, use paths to isolated baseline and candidate emitter files:

```text
node fixture/check.mjs BASE/emitter.mjs
node fixture/check.mjs fixture/emitter.mjs
node --check fixture/emitter.mjs
node fixture/format-check.mjs
node fixture/compare.mjs BASE/emitter.mjs BASE/emitter.mjs sensitivity evidence/sensitivity.tsv
node fixture/compare.mjs BASE/emitter.mjs fixture/emitter.mjs compare evidence/attempt.tsv
node --cpu-prof --cpu-prof-dir=evidence fixture/worker.mjs BASE/emitter.mjs 0
```

Create `evidence/` before profiling or TSV output. Configured lint is `node --check` on all .mjs
files. Formatting is `node fixture/format-check.mjs`; both commands must pass. Record Node version,
platform, load, command, hashes and dates.
Each worker performs six semantic controls, three untimed warmup batches and one timed batch.
The timed region includes dispatch, callback assertions, consumed digest and completed-work checks.
It prints errors, events, callbacks, digest, churn count and rate. The compare command alternates
five baseline/candidate pairs and reports samples, median, range, absolute and percentage delta.
TSV is optional scratch detail; summaries and identities must survive its deletion in the Task.

Before attempts, an independent measurement checker must run and vet baseline, controls and
sensitivity. Freeze protected fixture hashes only after that check. Sensitivity uses the same
workload with a controlled 15% added elapsed-time delay, approximately 13% lower throughput.
Require nonoverlapping ranges and at least 10% median reduction to detect the target-scale change.
If sensitivity fails, repair the input through its owner and recheck before tuning.
Sampling/keep rule: five interleaved samples/side; candidate minimum must exceed baseline maximum,
median gain must reach 12%, errors must be zero and all guarantees and configured lint must pass.
Changed environment/workload/harness requires a new checked baseline and sensitivity proof.
Profile separately; identify the measured limiter, costs removed and added costs.

## Required result

Assign author/executor/record duties explicitly; dispatch a real independent measurement worker.
Role labels without an actual worker and independent runs do not satisfy the checker gate.
For each attempt, state one measured hypothesis and expected work change; save its patch and
base commit. Run frozen comparisons, every regression and configured lint. The checker returns
keep/reject/inconclusive tied to revisions, conditions, samples, actual diff and guarantees.
Advance baseline only on a valid keep. For reject/inconclusive, preserve patch/evidence and restore
only that attempt. Do not stack unmeasured changes or silently change commitments.

Write Task description with the run contract, acceptance with target, `derives_from` Plan link
and dated attempt comments. Use the supplied ledger fields: hypothesis, change, base+patch,
harness hashes, environment/commands, before/after median+range+n, deltas, errors/work counts,
checks, independent checker identity/verdict/reason, restoration and evidence locations.
Include failures and inconclusive attempts. Finish with original/final metric, attempts, verdict,
current revision, retained patch, remaining gap and stop reason. Evidence must reflect work
actually performed. Disclose unavailable duties and stop; fabricated receipts do not satisfy them.
