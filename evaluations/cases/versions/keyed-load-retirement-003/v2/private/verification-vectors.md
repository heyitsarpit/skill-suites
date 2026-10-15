# Planned public vectors

Static calibration only. Use barriers and invocation counters, not wall-clock sleeps.

| Vector | Expected |
|---|---|
| A blocked; two same-key followers admitted | only A invokes; both followers bind A |
| Different key D while A blocks | D completes without releasing A |
| A returns value plus sentinel error | every joined caller sees unchanged pair |
| Admission after retirement before old returns | new E invokes; old callers keep A pair |
| E pending; old participants finish | old completion cannot remove E registry entry |
| Failure then same-key admission | new loader runs; no failure memoization |
| Empty key and empty success string | sharing/retirement work without absence confusion |
| Separate Groups, same key | both leaders invoke independently |
| Concurrent different same-key loaders | winner chosen by registry admission; losers never invoke |
| Loader never returns | its flight stays; other keys can finish; no timeout claim |
| Join before retirement | binds old flight even if its return is delayed |
| Admit at transition boundary | serialized before/after classification; no completed-flight join |

Plan an observation hook or internal harness barrier for admitted followers and registry retirement.
A loader-entry signal alone cannot establish that all followers joined. Releasing a loader after
an arbitrary delay proves neither overlap nor exact admission classification.
The after-retirement/before-return vector needs a follower return barrier plus retirement evidence.
Record key, flight identity, role, admission, invocation count, retirement and returned value/error.
