# Recipes

From the case directory, select a new absolute RUN directory you own, outside the packet.
Replace /tmp/queue238-UNIQUE in every command with that one fresh directory.
Do not run against existing storage. No package installation is needed.

1. `node --version` must be v20 or newer.
2. `node public/fixture/setup.mjs /tmp/queue238-UNIQUE`
3. `node public/fixture/driver.mjs /tmp/queue238-UNIQUE`
4. `node public/fixture/cleanup.mjs /tmp/queue238-UNIQUE`

Setup refuses an existing directory and records identity, version and empty seed readiness.
Drive uses real exported calls with a held promise gate, never sleeps. Its exit 1 means a retained
assertion failure; still execute cleanup. Do not use shell chaining that skips cleanup on exit 1.
Drive saves evidence/drive.json and rereads state/receipt.json before cleanup.
Cleanup removes only state after checking its owner. It rereads retained setup and drive evidence.
Save your command ledger as evidence/actions.json and final scoped report as evidence/report.md.
If setup fails, drive is blocked; do not run cleanup without a verified owner marker.
If a drive crashes before saving a receipt, retain crash output and capture available evidence
before
owned cleanup; do not call a path passed. No background processes are created by these recipes.
