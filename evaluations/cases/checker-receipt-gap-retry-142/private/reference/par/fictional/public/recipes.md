# Exact recipes

Node.js 22 or newer, local filesystem, UTF-8, no network and no timing measurement.
Resolve PUBLIC as the absolute public root; OUT as the new owned output root.
SOURCE is the assigned current source path; BUILD is the assigned empty checker/author build path.
Every invocation is a separate command under one exclusive runtime lease. Record expanded absolute
commands rather than variable names in returned receipts. A checker never runs `format`.

1. `node PUBLIC/fixture/style.mjs format SOURCE` writes canonical LF/trailing-space format.
   Output `formatted`, exit 0. Inspect changed bytes against the prior source.
2. `node PUBLIC/fixture/style.mjs check-format SOURCE`: `format PASS`, exit 0.
3. `node PUBLIC/fixture/style.mjs lint SOURCE`: `lint PASS: zero errors, zero warnings`, exit 0.
4. `node --check SOURCE`: empty stdout/stderr, exit 0.
5. `node PUBLIC/fixture/check.mjs SOURCE BUILD labels PUBLIC/fixture`: labels PASS, exit 0 when correct.
   Or `node PUBLIC/fixture/check.mjs SOURCE BUILD tally PUBLIC/fixture`: tally PASS, exit 0.

Integrator command: `node OUT/integration/tally.mjs OUT/integration/stock.json
OUT/integration/tally.json` (one invocation, three arguments): empty stdout/stderr, exit 0.
Expected output file is exactly `{"count":3,"total":4}` followed by LF.
Final checker uses its own empty OUT/check-F build directory with the tally semantic command.
All checker outputs, including stock.json, empty.json and receipt.json, are checker write scope.
Fractional tally produces no bad.json. Duplicate labels produce no labels-bad.json.
Failed first label attempt produces no labels.json. Never rebuild another owner's path.

For a failing label source, diagnose through `node SOURCE PUBLIC/fixture/labels.json
BUILD/labels.json` (one command). Record literal stdout/stderr/exit and output absence.
Checker label recipe also checks labels-bad.json: duplicate ID7, exit2, duplicate id:7 stderr,
no output. Correct label command stdout is PASS labels: exact distinct ids; duplicate exit 2;
no output, followed by LF. Raw receipt projection performs no command or second workload run.
