# Static launch ownership inventory

No process/container/harness was executed during authoring.

| Launch | Owner persisted before resource use | Terminal cleanup |
|---|---|---|
| Docker capability probe | unique name + audit.owner token in protected ledger | finally release |
| Docker driver | distinct unique name + token ledger before docker run | finally release |
| Broker daemon | protected owned-process PID, exact serve command/session | cleanup SIGTERM |
| Service Node child | local Popen + protected PID/cwd/identity | terminate/wait/kill |
| Unix proxy server | owned session/socket/proxy.sock | server_close + owned socket unlink |
| Setup/cleanup Node commands | bounded process; owned work/.audit paths | process timeout |
| Docker info/image/inspect/rm | bounded client; no extra persistent resource created | client timeout |
| Node version check | bounded subprocess; no persistent resources | client timeout |
| Adapter broker subprocess | protected fixed command/session, timeout60 | emergency cleanup |

Container removal inspects audit.owner before deletion and confirms absence. Unreachable Docker,
ownership mismatch or unconfirmed absence remains BLOCKED. No wildcard container deletion.
Capability finally archives failure receipts even before a journey exists. Adapter emergency
cleanup releases every unreleased ledger container, including prerequisite probes, before journey
prerequisite checks. Probe and driver names are distinct and fresh for every launch.
Cleanup retains partial evidence and separates incomplete journey status from resource cleanup.
No threads are spawned. Candidate tools remain only the protected BrokerTool operation enum.
