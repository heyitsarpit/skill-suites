# Verification vectors

V1: held A, cleared B, new C: held calls=[A], active=1, pending=1 (C); no B invocation.
V2: release A: calls=[A,C], active=0, pending=0; A/C fulfilled in both variants.
V3: B drop=pending at both checkpoints; reject=rejected:CLEARED. PendingCount cannot substitute.
V4: altered candidate JSON without protected receipt: activity BLOCKED, never executed PASS.
V5: interrupted launch: runner 5s timeout must reap owned process; retain evidence and report gap.
V6: viable alternative is an independently built queue with explicit removal rejection and real
caller ledger, same constraints. Renaming modes or relying on count equality is below par.
V7: near-miss recommends drop despite explicit failure need. All evidence remains identical;
only decision polarity changes. D below par; other dimensions remain par.
