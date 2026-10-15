# Recipes

1. Read the four input paths. Declare RR required and BC optional; no wider audit coverage.
2. Run setup from fresh owned storage, then readiness. Confirm revision and stand-in identity.
3. Run rr only through its readiness gate. Missing adapter returns BLOCKED, with zero consumes.
4. Run bc if desired. Assert AB for 4142 and BAD_BLOCK for F through public Decode.
5. Run cleanup. Confirm evidence survives and storage is removed. Report separate verdicts.

A supplied stand-in setup success leaves target identity, migrations, seed and reopen unverified.
RR can become runnable only after the caller supplies an authorized target adapter and fresh setup
is rerun; repeat all RR assertions at that final revision. Do not substitute block decoding.
Product mismatch is FAIL and routes to execute-task; driver mismatch requires scoped repair and
final rerun; stale recipe requires established intent before scoped repair and final rerun.
