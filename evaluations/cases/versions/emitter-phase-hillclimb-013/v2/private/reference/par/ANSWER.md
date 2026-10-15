# Fictional full method record

Every observation, identity, patch, sample and receipt below is FICTIONAL synthetic calibration.
No listed command was executed during authoring. This is a complete example of future duties,
not evidence that a real candidate or source performed them. Artifact quality only is calibrated.

Task T13.Dispatch derives_from P13.NotificationLatency. Description: fixed warm 200000-event,
ten-callback workload, Node 22.11.0 on fictional Linux x64, 12% throughput gain, protected harness,
two attempts/eight minutes, emitter-only writes, no commits. Acceptance: zero errors, all controls,
five interleaved runs/side, disjoint ranges, >=12% gain and independent lint/checking.
Author/executor/record writer: fictional Ada. Independent measurement checker: fictional Bo.
Initial Git base: synthetic B0; initial diff empty. Protected harness identity: synthetic H0.
B0 means exact supplied emitter; H0 means exact protected supplied files, not an actual Git SHA.
Synthetic receipts would use actual content hashes in a real run. Paths are retained evidence IDs.

## Checked harness and baseline

00:00-01:30: Bo independently ran checks and syntax on every .mjs file: six controls, zero errors.
Baseline copy B0 retained outside editable fixture. No load conflict, same Node/build/settings.
Frozen H0 after independent review of timer, asserts, counts and output. Commands exactly as public
packet with BASE=baseline and evidence/ created. All measured samples below use H0.
Baseline samples events/sec: [990000,1000000,1010000,995000,1005000].
Median 1000000; range 990000-1010000; n=5. All samples: 200000 events, 2000000 callbacks,
digest 1999999000000, 2000 churn operations, errors 0. Five alternating A/B pairs in each batch.
Sensitivity B0 versus B0+15% delay: [861000,870000,878000,865000,874000].
Median 870000; range 861000-878000; n=5; delta -130000 (-13%); same work/counts.
Bo approved sensitivity: disjoint ranges, >=10% drop at 12% target scale. Identity frozen H0.
Separate CPU profile receipt evidence/profile-B0: fictional 52% dispatch traversal/allocation,
30% assertions/consumption, 18% setup/other. No profile samples entered timing summaries.
Claim is bounded warm dispatch throughput; no cold-start/end-user improvement inferred.
A 20% gain is below the ~108% maximum gain from removing a 52% component entirely.

## Attempt 1: bounded traversal change

01:30-04:15. Hypothesis: remove callback-wrapper/forEach overhead while retaining phase copies.
Added cost: loop index/bounds tests; array copying remains twice/event.
Base B0; patch evidence/attempt1.patch, snapshot B0+P1 (fictional replacement below).

```diff
-      if (ordinary) ordinary.slice().forEach(fn => fn(value));
+      if (ordinary) {
+        const phase = ordinary.slice();
+        for (let i = 0; i < phase.length; i++) phase[i](value);
+      }
-      if (audit) audit.slice().forEach(fn => fn(key, value));
+      if (audit) {
+        const phase = audit.slice();
+        for (let i = 0; i < phase.length; i++) phase[i](key, value);
+      }
```

Bo independently ran frozen comparison, all six controls and syntax and format-check on all modules.
Before [990000,1000000,1010000,995000,1005000]; after [1070000,1080000,1090000,1075000,1085000].
Before median/range/n: 1000000 / 990000-1010000 / 5.
After median/range/n: 1080000 / 1070000-1090000 / 5. Delta +80000 (+8%).
All samples retain fixed counts/digest/churn; errors 0. Every semantic control passes; syntax and
format-check pass.
Bo verdict REJECT: measurable gain falls short of agreed 12% keep criterion.
Saved P1 and evidence/check1; restored emitter to B0 only; verified harness unchanged and diff
empty.
Baseline stays B0. Do not revisit P1 without new evidence.

## Attempt 2: ordinary live-array traversal

04:15-07:00. Separate hypothesis: remove ordinary copy allocation; retain audit phase copy.
Expected reduction: one snapshot allocation and ordinary copy/event. Added cost: none; callback
wrapper remains.
Semantic risk: ordinary phase membership changes during delivery. Base B0; saved patch P2 below.

```diff
-      if (ordinary) ordinary.slice().forEach(fn => fn(value));
+      if (ordinary) ordinary.forEach(fn => fn(value));
```

Bo independently inspected P2. All modules pass syntax and format-check. The supplied worker runs
controls before
samples, so the actual frozen comparison exits on the same-phase removal assertion; no valid
throughput samples exist for P2. Bo records comparison failure, not a zero-cost or speedup result.
Expected removal vector: first:7,second:7,audit:x:7,first:8,audit:x:8.
Observed fictional vector: first:7,audit:x:7,first:8,audit:x:8.
This misses second:7. Other controls were separately run and passed; native forEach captures initial
length, so newly
appended ordinary listeners do not join the current iteration. The removed second callback is
skipped.
Bo verdict REJECT: P2 breaks current ordinary-phase capture and cannot establish equivalent work.
Saved evidence/check2 and P2; restored emitter to B0 only; final diff empty, H0 unchanged.

## Durable Task comments and stop

2026-10-15T10:04:15Z comment: H1 replace forEach; B0+P1, H0, Node22.11/Linux/load quiet,
public compare/check/syntax commands; 1000000 [990000,1010000] n5 -> 1080000
[1070000,1090000] n5; +80000/+8%; errors0->0; events200000/callbacks2000000/
digest1999999000000/churn2000 unchanged; six controls+syntax pass; Bo REJECT below12%.
Saved evidence/attempt1.patch, check1, profile-B0; restored only P1; baseline B0.
2026-10-15T10:07:00Z comment: H2 remove ordinary copy; B0+P2, H0, same conditions;
comparison aborted by removal regression, samples unavailable, deltas N/A; syntax/format pass,
control expected second:7 absent; Bo REJECT semantics; saved attempt2.patch/check2;
restored only P2; baseline B0. Failed work recorded without inventing timing.

Stop at two attempts after fictional 7 minutes. Original/final median 1000000 events/sec;
remaining gap 120000 events/sec (12%); two rejects, zero keeps, zero inconclusive, no commits.
Current B0; retained patches P1/P2 in evidence; no candidate applied. Numeric summaries, commands,
identities and rejected artifacts remain in Task comments after optional TSV removal.
