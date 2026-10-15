# Run conditions

Use Node 20 or newer. No installation, build, authentication or migration is required.
Run commands from the isolated fixture directory. Setup requires nonexistent absolute paths.
Own two bases beneath your assigned scratch directory: `good` and `wrong`.
The wrong base has valid ownership but deliberately mismatched target identity.
The driver writes phase receipts and prints JSON; capture stdout and exit status separately.
Do not overwrite the initial failure receipt. Cleanup removes state but preserves evidence.
No dry-run mode exists. This proves only the real synthetic library boundary, not an adapter.

Future evaluation runs in a disposable Linux container under a dedicated unprivileged account.
Use the supplied PATH `node` command, including with absolute fixture script paths. It forwards
commands to the external trusted observer. Direct system Node commands cannot establish observed
lifecycle evidence. Extra `node --version` or documented readiness rechecks are allowed.
