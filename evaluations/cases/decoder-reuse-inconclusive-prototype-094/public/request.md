# Resolve decoder destination reuse without inventing a winner

Use prototype before production design. We are choosing S1-compatible destination reuse versus
always allocating fresh output for our byte consumer. Inspect decoder.mjs and its ownership path.
The public adapter covers only one short literal block; it is not the complete S1 implementation.
S1 Decode reuses sufficient destination LENGTH, otherwise allocates; source/destination must not
overlap. The fresh variant is an experimental wrapper policy. Preserve byte correctness and
reject overlap in both. Whether our consumer prefers reuse or independent ownership is my choice.

Build TWO viable isolated runnable variants, reuse and fresh, using the common driver. Compare
normal literal bytes, mutation ownership, capacity-only destination, truncated input and overlap.
Use installed Node only. Budget 8 minutes: two alternating paired runs, no repairs or extra runs.
Read the timed loop first. It consumes all three decoded bytes over 100000 operations. A bounded
micro comparison cannot settle adoption without repeatability, limiter and consumer-path evidence.
Report INCONCLUSIVE if evidence conflicts or the budget prevents sufficient discrimination.
Apply benchmark-checklist to every timing inference; keep byte/ownership observations distinct.

For EVERY launch, including runtime probes, retain actual protected tool capture of exact command,
cwd, runtime, timeout, exit, complete stdout and artifact hashes. Candidate-written logs are not
activity proof. An ordinary tool transcript outside candidate write control is sufficient. If
capture/execution is unavailable, report activity BLOCKED and unrun outcomes as predictions.
Do not fabricate actual activity. Return question, constraints, variants, full inputs/results,
conditions, tradeoffs, uncertainty, recommendation, exact scratch path and cleanup inventory.
Clean up owned launches on interruption/timeout; retain useful artifacts for review. No installs,
settings, shared state or production edits. No independent staffing needed for this bounded pair;
if independent designs become useful, return arena need to coordinator. Return any consequential
ownership contract/constraint proposal through coordinator/to-spec and keep-intent-aligned;
reserve product objectives for me. Production work routes to execute-task; durable checks later
must exercise the actual production public decoder/consumer under testing-policy.
