# Required qualitative dimensions

Every dimension must reach par; no compensation. Public contract is the sole expectation source.

1. Ownership and phases: reuse existing owners; immutable per-phase snapshots, callbacks outside
   locks, exact A/B sequences and nested independence. Fail for live/global-snapshot semantics.
2. Contracts and enforcement: all public operations, validation, current-state rechecks, caps,
   conflicting/identical ids, acknowledgment uniqueness and protected storage. Fail for stale
   capacity authority or progress without confirmation.
3. External convergence: stable service keys, ordered consequences, every interruption window,
   ambiguous responses and replay reconcile partial states. Fail for treating a local lock or
   CreditConfirmed as proof notice committed.
4. Lifetime and progress: bounded retry scheduling/diagnostics, shutdown/no-late-call ownership,
   crash distinction and explicit fairness/service assumptions. Fail for unconditional liveness.
5. Verification and evidence: complete public vectors with derived results, real-boundary scope,
   unrun/static limits and N/A performance. Fail for invented execution or sample liveness proof.
