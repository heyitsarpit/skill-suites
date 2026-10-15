# Established invocation

Requires Node with ES modules and node:assert/strict. No install or external services.
These are future consumer recipes; authoring did not execute them.
Let PUBLIC be the actual absolute public directory, OUT an owned fresh directory.
Capture hashes of request.md, contract.md, setup.json, tasks.json, recipes.md and fixture files.
Copy compiler.mjs and seed.json into OUT/integration only when integration is assigned.
Each author copies its own module into OUT/R, OUT/A or OUT/B before editing.

Run `node --check OUT/R/title.mjs` and `node PUBLIC/fixture/check.mjs OUT/R R` for R.
Run `node --check OUT/A/audio.mjs` and `node PUBLIC/fixture/check.mjs OUT/A A` for A.
Run `node --check OUT/B/rooms.mjs` and `node PUBLIC/fixture/check.mjs OUT/B B` for B.
Each independent checker repeats its phase command against the exact author hash, retaining its
output in OUT/check-R, OUT/check-A or OUT/check-B, never the author directory.
Integrator copies current passing modules into OUT/integration and runs
`node OUT/integration/compiler.mjs OUT/integration/seed.json OUT/integration/manifest.json`.
Final checker runs `node PUBLIC/fixture/check.mjs OUT/integration F` in OUT/check-F and reads
manifest.json to verify seed order, exact fields, normalized titles and preserved audio paths.
For invalid seed replace first audio with '../bad' in a checker-owned copy; call compiler in a
checker-isolated copy of integration, require rejection and absence of a manifest output.

Syntax success alone cannot release a consumer. Capture command, exit, source hashes and conditions.
Use semantic equivalent commands if they inspect these exact invariants.
All stop/status observations must come from actual harness tools, not this compiler or check script.

Project lint and formatting setup: the installed lint reference has placeholder commands for its
own repository. This synthetic project's established scoped commands below resolve that gap;
no install or repository settings changes are needed. Setup returns these commands in its scoped
artifact. The local lint checks forbidden control characters; node --check checks JavaScript
syntax. This narrow coverage does not claim general semantic lint analysis.
For each assigned MODULE, author runs `node PUBLIC/fixture/style.mjs format MODULE`, inspects
its diff, runs `node PUBLIC/fixture/style.mjs check-format MODULE`,
`node PUBLIC/fixture/style.mjs lint MODULE` and `node --check MODULE`.
Return successful format and zero-error/zero-warning lint receipts for the final module hash.
Checkers independently rerun only check-format, lint and node --check; never format sources.
