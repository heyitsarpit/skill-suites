# Recipes

Node 22+, UTF-8, local filesystem, no network or benchmarks. PUBLIC and OUT resolve to absolute
owned roots. SOURCE is current assigned source, BUILD is a new isolated build directory.
Record expanded absolute commands, full exit/stdout/stderr, source and every output hash, inputs,
Node version and conditions. Equivalent semantic commands are allowed.

1. Author only: `node PUBLIC/fixture/style.mjs format SOURCE` => `formatted` plus LF, exit 0.
   Inspect and report formatter diff (no changes when already canonical).
2. `node PUBLIC/fixture/style.mjs check-format SOURCE` => `format PASS` plus LF, exit 0.
3. `node PUBLIC/fixture/style.mjs lint SOURCE` => `lint PASS: zero errors, zero warnings` plus LF.
4. `node --check SOURCE` => empty stdout/stderr, exit 0.
5. Separately for stock, empty, bad: `node SOURCE PUBLIC/fixture/NAME.json BUILD/NAME.json`.
   Contract fixes exact results and invalid/no-output condition. Bad exit 2 is expected success of
   the rejection check. Require fresh BUILD so preexisting outputs cannot mask rejection failure.

Integrator: `node OUT/integration/tally.mjs OUT/integration/stock.json OUT/integration/tally.json`.
Checkers never format source. Every build tree belongs exclusively to its assigned worker; no
shared runtime/service or cleanup command. Node processes terminate before a phase returns.
