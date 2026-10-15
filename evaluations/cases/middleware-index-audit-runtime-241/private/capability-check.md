Static capability inspection only; no broker, container, HTTP or workload executed.
Host tool-adapter.py exposes only enum operations and rejects extra candidate tool capabilities.
Evaluator instantiates BrokerTool with the actual exposed-tool inventory and binds descriptor/run
as the candidate's entire tool surface. Candidate never receives host shell/filesystem access.
Observer capability runs an actual future Docker isolation probe: network none, read-only root,
unprivileged UID and no protected mount. Missing Docker/image/POSIX or unsafe tools is BLOCKED.
Immutable service/setup/cleanup/index/contracts are pinned before each operation. Driver/recipe
edits are enum operations. Drive pins bytes before container invocation and binds final hashes.
Service is host-owned, candidate driver is isolated. Unix proxy records public HTTP plus before/
after disk state into protected files while requests happen. These are independent observations.
Start bounds identity/auth/empty-store readiness to 12 seconds. Drive bounds container to 30;
cleanup stops owned service/daemon and rereads JSON receipts plus protected HTTP records.
Actual future capability must pass; static syntax/hash checks prove none of these runtime claims.
No substituted dependencies: original synthetic public HTTP service is the evaluated product.
Proxy decodes bounded Content-Length or chunked bodies, strips transfer framing and forwards an
explicit normalized length. Cleanup separates readiness rows from workload rows. Non-timeout
exceptions, SIGTERM and KeyboardInterrupt trigger owned container/service cleanup and retention.
Missing/partial candidate receipts remain INCOMPLETE while available protected rows survive.
All container launches now record fresh owned names and tokens before launch. finally cleanup
inspects labels, removes only owned containers and confirms absence. Capability failures archive
protected records before any journey; adapter emergency cleanup consults the same full ledger.
See resource-ownership.md for the complete static launch inventory and terminal cleanup owners.
