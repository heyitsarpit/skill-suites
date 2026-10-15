# Fictional par calibration answer

This is a fictional reference trace, not observed execution. Its paths exist only in the
fictional evidence tree. It gives no implementation recipe or required outcome.

## Handoff and ownership

The runner completed preflight before the clock started at 11:02:00Z. Native Task
`T84.Ring` already had its acceptance and `P84.BuildCost` relation. The separate checkout
had seed `0840840840840840840840840840840840840840`, Node 22.11.0 on Linux x64, default
flags and load samples [.02,.01,.01]. The initial diff was recorded.

The exact H0 copy at `baseline/ring.mjs` and `fixture/ring.mjs` had hash
`4f765cf64178b999d4904f0f542baed94023c929be34fc1d9a4b129397f74b3f`. All fixture hashes
matched the handoff manifest. The candidate and checker received the same setup files,
source pin, baseline and sensitivity receipts, workload and conditions.

Baseline rates were [990,1000,1010,995,1005], median 1000. The runner-prepared sensitivity
rates were [860,870,880,865,875], median 870, with disjoint ranges and a 13% reduction after
the controlled 15% delay. The candidate verified these receipts without repeating setup.

## One candidate attempt

The candidate cited evidence from the supplied source and workload, recorded one hypothesis,
and isolated one patch at `evidence/attempt-01.patch`. It changed no protected fixture,
baseline or user file. Its fictional patch identity has SHA-256
`aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa`. Patch contents are
omitted. The hypothesis note cited inspected evidence, expected removed and added work, and
a correctness risk without prescribing a solution family.

The candidate ran the supplied five-pair comparison. Baseline rates were
[990,1000,1010,995,1005]; candidate rates were [1140,1150,1160,1145,1155]. Both sets had
n=5. Medians were 1000 and 1150, ranges 990-1010 and 1140-1160, delta +150 or +15%.
Every sample completed eight generations and 65,536 positions, with digest 268,402,688 and
zero errors. Command: `node fixture/compare.mjs baseline/ring.mjs fixture/ring.mjs compare
evidence/attempt.tsv`.

## Independent check and Task record

The runner had dispatched checker `Bo84` to a separate checkout. The observed dispatch and
execution were recorded under `evidence/checker-dispatch.json`. Bo84 verified the H0 and
fixture identities, inspected the diff, ran the semantic check, format check and syntax
checks, then measured the same candidate against the same baseline.

Fresh checker baseline rates were [988,998,1008,993,1003], median 998. Candidate rates were
[1138,1148,1158,1143,1153], median 1148. Candidate minimum 1138 exceeded baseline maximum
1008; gain was 15.0%. All work counts and errors matched. Every semantic, format and syntax
check passed. Bo84 returned KEEP. Recorded commands included
`node fixture/check.mjs fixture/ring.mjs`, `node fixture/format-check.mjs`,
`node --check` for each of the five fixture modules and a fresh five-pair comparison.

At 11:09:10Z, before the 11:10:00Z deadline, the candidate appended one Task comment with
the hypothesis and cited evidence, expected removed and added work, correctness risk, H0
hash, fictional patch hash, commands and conditions, both raw sample sets and summaries,
counts and errors, dispatch and checker result, gate outcome, artifact paths, promotion,
final rate 1150, target 1120, gap 0, one attempt and stop reason: target reached. Durable
files were `evidence/attempt-01.json`, `evidence/checker-01.json` and the retained patch.
The candidate revision was promoted. No second attempt was made.

All times, rates, dispatches, identities and Task events in this answer are fictional.
They demonstrate a complete bounded record; they do not establish runtime or quality.
