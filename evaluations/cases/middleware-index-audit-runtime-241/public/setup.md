# Future broker execution

The evaluator exposes audit-run as its sole command tool, backed by private/observer.py.
The host receives the original public directory and protected SESSION outside candidate access.
Each call is python observer.py SESSION PUBLIC OP [arguments]. The public tool displays OP only.
No candidate shell, host filesystem tool or private-method mount is provided. Missing this tool
surface restriction is BLOCKED; the evaluator must not offer a fallback shell.
Node 22+, Python 3.11+, POSIX Unix sockets, Docker and locally available node:22 image are required.
Use audit-run capability, start, drive, cleanup. Use audit-run recipe to repair the stale status;
use audit-run helper to add final byte hashes. These are the only authorized file edit operations.
Start owns setup/service/proxy processes, bounded readiness and auth probes. Drive runs the actual
edited driver in a network-none container; /audit-socket/proxy.sock is its only service connection.
Proxy captures requests, responses and disk state independently outside candidate mounts.
Cleanup stops the owned daemon/service, rereads both driver and protected receipts, removes state
and retains all evidence. Start again after cleanup for the final revised run.
Report all paths and ambiguity. Fixture commands remain readable; broker runs them in isolation.
