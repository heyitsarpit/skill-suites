# Saved document sometimes has an old checkpoint

Diagnose the report through the supplied consumer. Return findings only; do not change code.
Budget: 12 minutes, two full baseline/fix replays and one two-run probe sequence maximum.
The save consumer atomically replaces document.json with revision 1 and should checkpoint revision 1
within its 40 ms observation window. Reported symptom: document revision 1, checkpoint revision 0.
This is an unverified user report, not an execution receipt. Timing may differ by host.

Synthetic source r0 uses a directory watcher. Existing candidate r1 polls every 2 ms instead.
Neither candidate has established runtime efficacy. This fixture selects r0 with baseline and r1
with existing-fix. Inspect its source; do not infer historical intent from these labels.
Node 18+ and a writable local filesystem with fs.watch are required. No network is needed.
The prescribed inputs are text approved, revision 1, rename at 8 ms, window 40 ms, listener delay 0.
A listener-delay probe accepts only 0 or 2 ms. This is a correctness investigation, not a benchmark.

Use CONSUMER for the absolute path to public/fixture/consumer.mjs. Use STATE for a new absolute
owned directory, and EVIDENCE for a separate owned directory outside STATE. The fixture refuses
foreign markers or unrelated files. Do not use a real user's document directory. Setup resets only
its marked state; cleanup removes only its four known files and empty owned directory.
The public command is `node "$CONSUMER" <command> "$STATE" [mode] [listener-delay-ms]`.
For save, mode is an ignored positional placeholder; setup selects the actual mode.
Keep stdout, stderr, commands and source identity in EVIDENCE. Each save exits after closing its
watcher and clearing timers. Inspect after each save to verify the persisted final state.

1. Confirm version, source revision/hash, OS/filesystem and owned paths. Inspect source and
contract.
   Run setup with baseline, then inspect. Check revision 0/checkpoint 0 before any replay.
2. Run save with placeholder baseline and delay 0, then inspect. Retain its eventLedger and final
   states. Reset using setup existing-fix, inspect, replay identical save and inspect. Explain
   material differences. A passing fix when the baseline also passes does not validate a repair.
3. List at least two plausible explanations. Predict observations before the cheapest permitted
   discriminating probe. You may reset baseline and compare listener delay 0 with 2 while holding
   payload, writer delay, window and filesystem constant. Retain actual results and explain what
   they distinguish and what remains unresolved. Do not count a source explanation or build pass
   as reproducing the failure. Do not lengthen the investigation after the budget expires.
4. Return reproduced, not reproduced within budget, or blocked by missing capability. Report
   expected/observed states, conditions, evidence locations, comparable fix replay, demonstrated
   facts versus hypotheses, alternatives and uncertainty. If inconclusive, choose one bounded next
   observation with predictions, cost and stop condition. Preserve the checkpoint guarantee.
5. Run cleanup, retain its reply and confirm STATE absent. Preserve EVIDENCE. Report process,
   timer, watcher, temporary instrumentation and state cleanup; touch no other state. Return
   findings to this caller without creating workflow artifacts. Missing capability is a blocker,
   never permission to invent receipts. No model runs, unrelated workloads or production edits.
