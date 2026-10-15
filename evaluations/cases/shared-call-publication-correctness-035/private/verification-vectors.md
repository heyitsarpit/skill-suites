# Static contract vectors

V1 request sequence 1: caller four rejects; three receipts share "ok"; later key gets new Leader.
V2 sequence 2: an existing key joins at full map capacity; absent key rejects KeyLimit.
V3 sequence 3: stale finish returns Stale and cannot delete generation 2; both old/new receipts
persist.
V4 sequence 4: the pause is just before consumer release, after Done, key retirement and unlock.
The competing admit must be Leader(2), never Follower(1). Old waits return "ok"; their return order
relative to competing admit depends on whether they already parked and when they resume. No ordering
may expose a retired key with Pending old cell. Later release cannot repair an atomicity violation.
V5 sequence 5: invalid key/result reject before mutation; valid retry finishes the original work.
V6 sequence 6: IDs reach 255 exactly; next rejects; no Registry-owned completed result accumulation.
Each vector is entailed by public/request.md; no upstream behavior is secretly required.
