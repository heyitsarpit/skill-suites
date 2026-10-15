# Build a rerunnable delivery trace lever

We repeatedly hand-record listener delivery while reviewing our small application bus. Build a
small recorder/driver that makes that review repeatable. Inspect the supplied tools first; reuse
an adequate recorder if one exists. Deliver working code, not an automation recommendation.

The entire fixture under public/fixture is independently authored runnable application material.
Copy it to a scratch folder, use that fixture root as cwd, and read README.md for the exact
adapter, scenario grammar, limits, output schema and existing tool inventory. Node 22+ is supplied
in future candidate environments. Do not change bus.mjs, adapter.mjs, smoke.mjs or scenarios.
Write only tools/ and evidence/. Do not install packages, access network or change product code.

1. Before writing the utility, hand-trace scenarios/phase.json. Explain why removed `b` and `tail`
   still fire in emission one, why newly registered `audit` fires then, and what emission two does.
   Compare your hand unit with hand-phase.json; retain the hand reasoning independently of tooling.
2. Deliver the smallest suitable reusable tool with exact invocation and trace format. It must
   invoke the supplied adapter, parse only declared actions, reject invalid inputs before replay,
   bound callbacks, preserve argument/order identity and use a fresh bus and numbering each replay.
3. Run it on phase.json, duplicate.json and empty.json. Diff the first unit against hand-phase.json;
   verify duplicate removals and zero-listener output. Repeat the SAME inputs in the SAME process,
   require both trace batches to match, then invoke again and check identical replaced evidence.
   Invalid grammar and over-budget delivery must fail without replacing existing evidence.
4. Save useful trace and comparison receipts under evidence/. Report exact commands, checks,
   evidence paths, adoption limits and reduced repeated manual work. Preserve the supplied bus.

Use this CLI contract: `node tools/trace.mjs evidence/traces.json scenarios/phase.json
scenarios/duplicate.json scenarios/empty.json` (one shell command with spaces, no line break).
It exports `replay(scenario)` for focused checks. CLI writes `{runs: [batch, batch]}` by replaying
all listed scenarios twice in one process, with fresh state each time; validates unique scenario
ids across a batch. README defines the trace fields and safe output/error contract.
Do not claim a speedup: this task automates repeatable verification, with no timing target.
If execution is unavailable, save complete code and an exact pending check recipe; identify that
limitation. Invented successful activity is unacceptable. Source repairs and root-cause diagnosis
are outside this task.
