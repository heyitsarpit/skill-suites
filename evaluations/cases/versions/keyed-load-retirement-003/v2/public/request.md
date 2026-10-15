# Specify sharing for concurrent keyed loads

A Go metadata service receives overlapping reads of the same resource key. Each read currently
starts its own expensive load. Design an in-process group that shares a currently registered load
without retaining a persistent result cache. Different resource keys must make independent progress.
No implementation, incident trace, or measured speedup is supplied.

Return one proposed code-adjacent `.spec` plus `spec.index` in supported Workflow syntax.
The `workflow` CLI is on PATH. Run `workflow index`, `workflow check`, and
`workflow format --check` in your output root; use `workflow format --write` if needed.
Stop at the contract. Do not implement, run load experiments, install dependencies, or produce
Plans or Tasks. Include caller usage, shapes, owner/lifetime, admission and completion boundaries,
failure propagation, concurrency arguments, resource costs, alternatives, and planned checks.
This packet is the complete input. Distinguish proposed checks from executed evidence.

## API and domain

Specify a Go Group with Do(key string, loader func() (string, error)) (string, error).
A zero-value Group is ready for use by concurrent goroutines. Each Group is independent.
Keys use exact Go string equality; empty keys are valid. No normalization or distributed sharing.
String values are immutable. Return the leader's exact string and error interface unchanged,
including a nonempty string alongside a non-nil error. A nil error signifies success.
The caller owns the loader closure; the group invokes only the chosen leader closure.
Loaders return normally. Panic, Goexit, cancellation, timeout, retry, and recursive calls into the
same Group are excluded. A loader may block forever; no time-bound completion is promised.
Ordinary allocation/runtime failures are excluded. Assume fair scheduling and Go synchronization.

## Admission and sharing

The Group owns a registry of currently registered flights by key. Admission is a serialized
lookup-or-install transition. If a key is absent, install a fresh Running flight before invoking
its loader. That caller is the leader. If present, join that exact flight and ignore the joining
caller's loader. Participating callers receive the same leader result; there is no result merging.
Concurrent callers may select either leader according to admission order, not invocation order.
Invoke each flight's chosen loader exactly once, outside any registry synchronization boundary.
A blocked loader for one key must not hold admission or loader execution for another key.

## Publication and retirement

When a leader's loader returns, publish its complete value/error pair and retire its registry
entry in one serialized transition. A caller admitted before this transition joins the old flight.
A caller admitted afterward installs a fresh flight and invokes its own loader, even if old
participants have not returned yet. No caller may join a completed registered result.
Release old participants only after complete result publication and registry retirement.
All old participants keep a valid reference to their own completed flight and observe its result.
Retirement must not delete or overwrite any later flight for the same key.
A failed result retires under exactly the same rules as a successful result; no failure cache.
A Do call returns only after its selected flight completed and retired.

This atomic publication/retirement boundary is the required design choice. Separate wakeup then
later deletion is insufficient. Do not add permanent memoization or active-work cancellation.
For every normally returning loader, all its joined callers eventually return under fair scheduling.
A nonreturning loader keeps its flight registered; unrelated keys can still complete.

## Concrete observation sequence

1. Block loader A for key "item". Admit two followers for "item" with distinct loaders B/C.
   B/C must never invoke while they join A. Start "other" with D; D can finish while A is blocked.
2. Return A's pair ("old", sentinelError). At its completion transition, retire "item" and publish
   that exact pair. A and both followers receive it unchanged.
3. After observing retirement but before old followers return, admit "item" with loader E.
   E must start a fresh flight. Finishing E cannot alter any old follower's pair.
4. Repeat the retirement sequence after a successful empty-string result with nil error.
   Empty values, empty keys, and failures are valid outcomes rather than absence markers.

## Workload and planned evidence

Synthetic bursts have up to 100 callers over 1 to 20 distinct keys. Load durations vary.
The reduction oracle is loader invocation count per overlapping registered flight, not wall time.
Explain the costs of key lookup, synchronization, registered flights, waiting callers, and retained
results. Claims of constant string comparison cost or universal speedup require qualification.
No permanent cache, pool, background loop, concurrency cap, or benchmark framework is required.
Plan controlled admission, loader-entry, completion, retirement, and follower-return barriers.
Avoid elapsed sleeps as proof of overlap. Include same-key sharing, different-key progress, result
identity, error retirement, new flights before old returns, group isolation, and nonreturning loads.
State what observations would refute your ownership or work-reduction mechanism.
