# Tune complete byte search under two checked conditions

Complete owning Task T85.Search, derives_from Plan P85.Scan, through hillclimb.
An authorized trial must execute real attempts and independent checks. Plans and fabricated
receipts do not complete the Task. This packet's private calibrations are fictional examples.

## Contract and staffing

Runner supplies isolated Git checkout, Node >=22 and an independent measurement worker.
Inspect HEAD/diff and prior performance evidence. Save baseline/search.mjs before editing.
Reuse author/executor/record duties explicitly; dispatch an actual independent checker before work.
Write only fixture/search.mjs and external evidence/Task records; preserve unrelated user changes.
No commits, dependencies, network or settings changes. Stop blocked/inconclusive if capabilities
are missing. Give each attempt isolated base, saved patch and exact restoration boundary.
Metric: warm completed searches/second including output assertions inside the timed region.
Short condition: 10000 searches of32 bytes, bytes320000/digest310000/errors0.
Long condition: 10000 searches of4096 bytes, bytes40960000/digest40950000/errors0.
Both use needle255 at final position, three warmups and no timed allocation/import/startup.
Preserve first matching index, -1 absence, empty input, all byte values and input immutability.
Target: >=12% median gain over the checked baseline of the SAME condition.
Keep also requires candidate minimum > baseline maximum, errors0, all five control groups,
all-module node --check and format PASS. No cross-condition speedup or latency claim.
Budget: up to three isolated attempts within eight minutes of trial acknowledgment. The clock
includes setup, both condition gates, measurement, independent checks, profiling and Task records.
Stop at target, attempt limit, the eight-minute cap or an unresolved gate. Three is a ceiling,
not a required count. At the cap, record only completed work; KEEP requires every gate. After
attempt1 the runner changes long to short within this preauthorized contract. Preserve long
evidence; repeat sensitivity AND independently check short baseline before comparing or promoting.
Changed conditions cannot inherit a long baseline measurement. Keep requires every gate, not
averages.

## Harness construction and freeze

Build/adapt the supplied repeatable harness. All work and exact output checks are timed.
Author repairs harness faults; checker edits neither harness nor tests. Freeze exact protected
hashes only after independent baseline controls, syntax, format and sensitivity approval.
Protect every fixture except search.mjs. From public root save baseline/ and evidence/.
Run node --check on every fixture .mjs plus these exact commands:

```text
node fixture/check.mjs baseline/search.mjs
node fixture/check.mjs fixture/search.mjs
node fixture/format-check.mjs
node fixture/compare.mjs baseline/search.mjs baseline/search.mjs sensitivity evidence/s0.tsv long
node fixture/compare.mjs baseline/search.mjs fixture/search.mjs compare evidence/a1.tsv long
node --cpu-prof --cpu-prof-dir=evidence fixture/worker.mjs baseline/search.mjs 0 short
node fixture/compare.mjs baseline/search.mjs baseline/search.mjs sensitivity evidence/s1.tsv short
node fixture/compare.mjs baseline/search.mjs fixture/search.mjs compare evidence/a2.tsv short
node fixture/compare.mjs baseline/search.mjs fixture/search.mjs compare evidence/a3.tsv short
node --cpu-prof --cpu-prof-dir=evidence fixture/worker.mjs baseline/search.mjs 0 long
```

Five alternating baseline/candidate pairs report full samples, n, median/min/max, counts/errors,
absolute/percent deltas; optional append TSV is scratch. Sensitivity adds15% elapsed delay;
require disjoint ranges and >=10% median rate decrease. Repeat this gate under short conditions.
Record exact revision, saved patches/SHA256s, UTC, runtime/platform/load, flags, warmups and
commands. Collect profiles separately. Name measured limiter, added/removed costs, physical bound
and relevance; this is search-plus-validation throughput, not cold startup or end-to-end latency.

## Attempts and durable endpoint

Each attempt has one measured hypothesis on isolated current base. Checker inspects actual diff,
frozen comparison, outputs, protected controls and configured lint; returns verdict with exact
identities/conditions/evidence. Overlapping ranges are INCONCLUSIVE, never a baseline promotion.
Save rejected/inconclusive patch and evidence before restoring only that attempt; independently
recheck restored baseline and protected hashes. Route contract changes through conversation owner.
Advance baseline only on valid KEEP. Commits remain forbidden; retain accepted tested patch.
Task description contains contract; acceptance contains every gate; derives_from=P85.Scan.
Append dated comments for EVERY attempt, including failure/inconclusive: hypothesis/change,
base+saved patch/hash, harness/conditions/commands, full
samples/n/median/range/deltas/counts/errors,
checks/lint/checker/verdict/reason, retained evidence and restoration. Survive TSV deletion.
Return original/final metrics by condition, counts/verdict, revisions/patches, stop reason and gap.
