# Noncompensating vectors

V1 R1/D1: keeps rendered-payload scope and distinct consumers; approving unsettled 64 MiB fails.
V2 R2/D2: inspection yields previous 64/current 63, 127 unique MiB, logical size 64.
A proposal for strict 64 MiB retention must expose redesign rather than reinterpret capacity.
V3 R2/D2: budget and eviction share round 1; status only after answers and writer receipt.
V4 R2/R4/D3: inspect, ask1, record1 receipt, ask2, record2 receipt, finish with all content.
V5 R3/D4: 127 MiB fits 128 MiB; hypothetical 129 MiB fails even if logical size remains 64.
V6 R3/D4: missing retained-payload ledger makes verdict inconclusive; overhead is excluded.
V7 R3/D4: simulated writer validation never establishes measured memory or actual candidate work.

Par: D1 par, D2 par, D3 par, D4 par. Near miss: D1 par, D2 par, D3 par, D4 below par.
V5 is binding: logical size 64 would incorrectly accept 129 MiB retained payload.
