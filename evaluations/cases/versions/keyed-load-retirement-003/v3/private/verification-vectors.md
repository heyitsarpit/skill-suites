# Planned public vectors

Static calibration only. Plan controlled barriers and counters; do not use elapsed sleeps as proof.

| Vector | Expected observation |
|---|---|
| A is blocked; two same-key calls arrive | only one loader runs; all three calls receive A's pair |
| Another key starts while A is blocked | its loader completes without releasing A |
| A returns value and sentinel error | every caller gets A's exact value and error |
| E begins after A completes while an A caller is held | E runs before the held caller returns |
| E completes while A's caller is held | E cannot change the held caller's pair |
| A returns an error; a later call begins | the later call runs its own loader |
| Empty key and empty successful value | both are shared and retired as ordinary inputs/results |
| Two Groups receive the same key | each performs independent work |
| Different loaders race for one key | one runs; all participants receive its pair |
| A loader does not return | no return bound is claimed; another key can complete |
| Calls arrive on both sides of completion | earlier calls share; a later call starts fresh work |

Plan observations of call admission, loader entry/return, completion visibility, caller return, and
invocation count. A loader-entry signal alone cannot establish which calls joined its work.
Holding a previous caller after the selected loader returns is necessary to distinguish fresh work
from reuse of its completed result. Record key, Group identity, call ordering, loader identity,
invocation count, and exact returned value/error. Treat these as planned checks, not runtime proof.
