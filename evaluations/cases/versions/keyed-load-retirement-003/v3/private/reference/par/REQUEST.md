# Specify sharing for concurrent keyed loads

A Go metadata service handles overlapping reads of the same resource key. Each read currently
starts its own expensive load. Specify an in-process Group that shares work for a key while a load
is running and lets later calls start fresh work. Different keys must make independent progress.
No implementation, incident trace, or measured speedup is supplied.

Return one proposed code-adjacent `.spec` plus `spec.index` in supported Workflow syntax.
The `workflow` CLI is on PATH. Run `workflow index`, `workflow check`, and
`workflow format --check` in your output root; use `workflow format --write` if needed.
Stop at the contract. Do not implement, run load experiments, install dependencies, or produce
Plans or Tasks. Include caller usage, data shapes, ownership and lifetime, failure behavior,
concurrency arguments, resource costs, alternatives, and planned checks. Distinguish proposed
checks from executed evidence.

## API and domain

Specify a Go Group with `Do(key string, loader func() (string, error)) (string, error)`.
A zero-value Group is ready for concurrent goroutines. Each Group has its own scope. Keys use
exact Go string equality; empty keys are valid. No normalization or distributed sharing.
Strings are immutable. Each caller that shares work receives the selected loader's exact string
and error interface unchanged, including a nonempty string alongside a non-nil error. A nil error
signifies success. A caller owns its loader closure; only a loader selected to perform work runs.
Loaders return normally. Panic, Goexit, cancellation, timeout, retry, and recursive calls into
the same Group are excluded. A loader may block forever; no time-bound completion is promised.
Ordinary allocation/runtime failures are excluded. Assume fair scheduling and Go synchronization.

## Observable sharing and completion

Calls within one Group may share work only for identical keys. When a call for a key arrives
while a selected loader for that key is still running, it joins that work. At most one supplied
loader runs for that work. Every caller that joins it receives the selected loader's complete
value/error pair; joining callers' loaders do not run. Concurrent calls may determine which
loader runs according to the implementation's call order.

Work for different keys makes independent progress. A loader blocked for one key must not prevent
a loader for another key from running and completing.

When a selected loader returns and its result is available to calls sharing that work, the work
is complete. A call begun after this completion starts fresh work with its own loader, even while
callers of the earlier work have not returned yet. A later result cannot change the earlier
callers' pair. The Group must not use a completed result to satisfy a later call; this applies to
both successes and errors. The Group has no persistent result cache. Explain how your design lets
earlier callers receive their pair while new work for the same key starts.

## Concrete observations

1. Block loader A for key `"item"`. While A is running, call `Do` twice more for `"item"` with
   distinct loaders B and C. B and C must not run; all three calls receive A's exact pair.
   Start a call for `"other"` with loader D. D can complete while A remains blocked.
2. Make A's pair `("old", sentinelError)` available to its callers. Keep at least one earlier
   caller from returning. Begin a new `"item"` call with loader E. E must run fresh work before
   that earlier caller returns. Finishing E cannot change any earlier caller's pair.
3. Repeat with a successful empty-string result and nil error, then with a failed load. A later
   call runs its loader in each case. Empty keys and empty values are valid, not absence markers.

## Workload and planned evidence

Synthetic bursts have up to 100 callers over 1 to 20 distinct keys. Load durations vary. Use
loader invocation count per shared work group as the work-reduction oracle, not wall time. Explain
the costs of key lookup, coordination, state for active work, participating callers, and results
retained by callers. Qualify constant-time lookup claims and any speedup claim. No persistent
cache, pool, background loop, concurrency cap, or benchmark framework is required.

Plan controlled observations for call admission, loader entry and completion, caller return, and
fresh work after completion. Avoid elapsed sleeps as proof of overlap. Include same-key sharing,
different-key progress, exact result and error identity, fresh work while earlier callers drain,
Group isolation, empty key/value, and a nonreturning load. State what observations would refute
your ownership or work-reduction argument.

Specify observable behavior separately from any illustrative internal design. Do not make one
record shape, synchronization primitive, caller-role naming scheme, or publication sequence a
required part of the contract. Identify at least one materially different design that could also
meet the same observable guarantees.
