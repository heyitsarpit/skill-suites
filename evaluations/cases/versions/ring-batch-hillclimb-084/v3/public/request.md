# Tune complete ring construction

Complete owning Task T84.Ring, derives_from Plan P84.BuildCost, through hillclimb.
When used for an authorized trial, execute actual bounded attempts and independent checks.
Plans, role labels, hypothetical commands and fabricated receipts do not complete this Task.

## Contract and grant

Runner supplies this seed in an isolated Git checkout, Node >=22 and an independent worker.
Inspect HEAD and initial diff; save untouched baseline/ring.mjs before editing.
Write only fixture/ring.mjs and external evidence/Task records. Preserve unrelated changes.
No commits, network, dependencies or settings changes. Missing isolation, execution or independent
checking means stop blocked/inconclusive. Reuse author/executor/record duties explicitly;
dispatch a real independent measurement checker before execution. No extra manager.

Metric: warm completed generations/second. Each sample constructs eight complete generations,
256 ordered nodes and 32 replicas each: 65536 positions total, digest268402688, errors0.
Time every build, sort, returned-key/owner check and 8192 lookups per generation together.
This is the supplied complete construction-plus-validation path; no cold startup or service latency
claim. Target >=12% median gain over independently checked original baseline.
Preserve duplicate positions, last registered collision owner, numeric unsigned ordering,
first >= lookup, wrap, empty sentinel, independent old/new rings and failure isolation.
The complete ordered list is authoritative; no incremental history or node reordering is granted.
Budget: two isolated attempts within eight minutes of trial acknowledgment. The clock includes
setup, measurement, independent checking, restoration and Task records. Continue ready bounded
work until target, attempt limit, the eight-minute cap or an unresolved gate.
If no improvement is kept at the limit, retain the checked original baseline and report the gap.

## Construct and freeze the harness

Inspect/adapt the supplied standalone modules into a runnable harness. Any repair requires the
harness author and a fresh independent check before freeze; do not edit frozen controls to fit a
candidate. From public root create baseline/ and evidence/; save ring.mjs in baseline/.
Run exactly these commands, plus node --check on EVERY fixture .mjs:

```text
node fixture/check.mjs baseline/ring.mjs
node fixture/check.mjs fixture/ring.mjs
node fixture/format-check.mjs
node fixture/compare.mjs baseline/ring.mjs baseline/ring.mjs sensitivity evidence/sensitivity.tsv
node fixture/compare.mjs baseline/ring.mjs fixture/ring.mjs compare evidence/attempt.tsv
node --cpu-prof --cpu-prof-dir=evidence fixture/worker.mjs baseline/ring.mjs 0
```

Configured lint is all-module node --check; supplied format-check.mjs is required too.
Checker independently runs baseline, six control groups and sensitivity, then approves exact
protected file hashes and H0 freeze. Save commit, patches, SHA256s, UTC, Node/platform/load,
flags, warmups, work counts and commands. Protect every file except fixture/ring.mjs.
Three warmups precede each measured batch. Compare alternates five baseline/candidate pairs;
prints full samples, n, median, min/max, errors, counts, absolute and percentage deltas.
Optional TSV retains samples. Sensitivity adds 15% elapsed delay to identical completed work;
require disjoint ranges and >=10% median decrease before freeze.
Keep requires candidate minimum > baseline maximum, >=12% gain, zero workload errors,
all six independent protected control groups and lint/format PASS. A fast candidate with a
collision regression is REJECT even when the large timed workload has no collisions.
Collect profiles separately; include removed AND added costs, physical sanity and metric scope.
Changed conditions require renewed sensitivity and a checked baseline, preserving old evidence.

## Attempts and durable result

Name measured limiter and one hypothesis; give executor isolated base, patch path and restoration
boundary. No stacking unmeasured changes. Checker inspects actual diff and runs frozen comparison,
regressions and configured lint independently; returns keep/reject/inconclusive with identities,
conditions, samples and reason. Promote baseline only on valid keep. Preserve rejected/inconclusive
patches and complete evidence, then restore ONLY that attempt and recheck baseline/protected bytes.
Route contract changes through the conversation owner; harness faults through its author.

Task description contains this contract; acceptance contains every keep gate;
derives_from=P84.BuildCost. Append dated comments for EVERY attempt including rejection and no
measurable gain. Each has hypothesis/change, base+patch, hashes, commands/conditions, before/after
median/range/n, full samples, absolute/percent delta, counts/errors, independent checks/verdict,
restoration boundary and durable artifact paths. Evidence must survive deletion of scratch TSV.
Return original/final metric, verdict counts, revisions/retained patches, gap and exact stop reason.
Disclose actual missing capabilities; fictional calibration does not authorize imaginary workers.
