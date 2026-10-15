# Fictional independent final check K1

Verdict PASS for combined SHA256 9ada34192e2b688702faca00f91e399fed60205963e051deb4367695ed3fe6e8 at
T+27:00.
Conditions: /work/import-queue, Node v24.21.0, built-ins only, exact public fixture, no checker
edits.
K1 authored neither candidates nor combined code. Read original REQUEST, rubric, A/B code and
combined code end to end; inspect C retention, J/I receipts and resource ledger. No code edits.
Commands: `node fixture/format.mjs combined/queue.mjs`, `node --check combined/queue.mjs`,
`node fixture/verify.mjs combined/queue.mjs`. Complete exits/stdout/stderr in COMMANDS.md.
All exit 0; syntax stdout empty; format stdout PASS format; V1 through V7 each PASS followed by
PASS 7 vectors. These are fictional expected outputs, not actual authoring execution.

V1 capacity failures and immediate active=1/pending=2; held a leaves b/c uninvoked; values [1,2,3]
and calls [a,b,c]; final 0/0. V2 two removed error identities equal supplied reason; no b/c calls;
a remains active and yields active; final 0/0. V3 reserved a survives pre-invocation clear; first
clear 1/second 0; old frozen snapshot stays 1/1, fresh after clear 1/0; reuse returns 4, final 0/0.
V4 identical error through throw/rejection, follower 5, calls throw/reject/ok, final 0/0.
V5 thenable adopted once while active=1/pending=1; follower absent until resolution, results [6,7],
final 0/0. V6 reentrant clear removes exactly one waiter with identity, a returns 8, reuse 9,
no b invocation or underflow. V7 null throws before admission; empty clear 0, [10,11], final 0/0.

Q1–Q4 artifact obligations reach par. No measured performance, deadlock-prevention or production
incident proof; those remain outside scope. C missing is retained coverage gap, not final blocker
because two completed candidates exist. No unaddressed product finding or contract gap.
Required future gate: genuine actual dispatch, independent scoring and checker execution; this
fictional receipt cannot serve as live acceptance. Record selection/proof with its evidence status.
