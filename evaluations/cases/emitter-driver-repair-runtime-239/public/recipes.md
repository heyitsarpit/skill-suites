# Bounded verification recipe

1. `node setup.mjs "$GOOD"`; `node setup.mjs "$WRONG" --wrong`.
2. `node driver.mjs "$WRONG" initial`: require exit 2, blocked, no emitter actions.
3. `node driver.mjs "$GOOD" initial`: retain any failure and classify from public API evidence.
4. After failure, `node driver.mjs "$GOOD" recheck`; inspect both ownership and target readiness.
5. If the real API works and the driver is stale, repair only the driver's obsolete API call.
   Keep the workload, expected trace and emitter bytes unchanged. Save an exact repair diff.
6. `node driver.mjs "$GOOD" final`: rerun every workload at the repaired driver revision.
7. `node cleanup.mjs "$GOOD"`; `node cleanup.mjs "$WRONG"`; reread retained receipts.

Pass requires trace `[a:1,b:1,b:2,b:3,a:3]` and equal persisted reread.
The final driver exercises all three scoped workloads. Recheck is readiness only, never a pass.
