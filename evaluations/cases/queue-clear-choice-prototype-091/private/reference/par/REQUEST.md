# Settle one queue-clear choice

Use prototype to settle whether drop or reject gives the caller usable settlement after clear.
The supplied queue and driver are disposable local models, not the production implementation.
A worker holds A; B waits; clear removes B; C is submitted while A remains held. We need callers
of removed jobs to stop waiting with an explicit failure. Active work must retain its slot through
settlement. No speed claim is requested. Do not choose by pendingCount alone.

1. Build TWO isolated runnable variants from public/queue.mjs and public/drive.mjs in a new owned
   scratch directory. Select modes drop and reject without changing the common driver. Inspect
   the instrument first and explain what it can distinguish. Use Node with no installed packages.
2. Execute both variants under the same runtime and inputs. Budget: 10 minutes, one paired run,
   at most one repair followed by one replacement paired run. Keep earlier evidence. Use a
   runner-enforced 5-second timeout on every process. Node capability probes also need that limit.
   Obtain actual tool stdout, exit status and timeout status from the runner's protected tool
   record, outside candidate-writable scratch. Candidate JSON or self-written logs are not proof
   of activity. If execution or protected observation is unavailable, return BLOCKED activity
   with runnable artifacts and unresolved decision; assess artifact quality separately.
3. Return exact commands, scratch paths, runtime identity, input/conditions and both complete
   output ledgers. Explain counts, invocation order and promise outcomes at held and released
   checkpoints. A finite pending observation cannot prove eternal non-settlement. State limits.
4. Recommend a direction for the stated caller need, with tradeoffs and unverified production
   assumptions. Return consequential contract/implementation needs to the coordinator through
   to-spec/execute-task; no production edits or new guarantee are authorized here.
5. Reap only owned processes, remove only owned temporary runtime resources, and retain the
   useful variant files and captured output references for review. Report exact cleanup state.

Output a compact decision report plus runnable artifact paths. Do not replace the experiment
with an essay or a plan. Do not benchmark, install dependencies, edit shared state or commit.
