# Fixed review packet

All records below are original fictional scenario evidence, not executed observations.
Comparison: base pub-base-7; target pub-target-8, exactly shared.go in this packet.
Base differs only at lines 26–27: it assigned fields before closing ready.
The surrounding consumer calls Group.Do and uses both returned value and error directly.
No adapter normalizes missing values. Loads in scope return normally; panic is out of scope.

## Existing intent sources

Plan.md @plan.LoadSharing.O1 (human accepted): suppress simultaneous same-key loads;
retire completed entries so later callers can refresh data. Reason: upstream values change.
Plan.md @plan.LoadSharing.D1 (human accepted): no persistent result cache in this Group.
Spec.md @spec.SharedLoad.C1: joined callers receive the leader's exact value and error.
Spec.md @spec.SharedLoad.C2: after leader return, next same-key call executes its own loader.
Task.md @task.Publish.T1 acceptance: C1 and C2 hold at the integrated Group.Do interface.

Newer objective note from human, 2026-10-15: "Make later same-key calls reuse the first
successful value forever so the upstream is contacted only once." No Plan or Spec acceptance
of a replacement is supplied. Do not assume the old or newer objective wins this conflict.

## Documented project standards

ST1: publish all result fields before releasing a joined caller's ready signal.
ST2: never hold the Group mutex while invoking a caller's loader.
A preference for sync.WaitGroup is not a documented standard.

## Supplied independent panel records

Mira, independent of implementer and Niko; both lenses covered:
M1: C1 and ST1 violated at shared.go:26–27. A joined caller can observe zero value/nil error.
M2: permanent reuse objective conflicts with O1/D1 and C2; human resolution needed.
Niko, independent of implementer and Mira; both lenses covered:
N1: duplicate of M1; waiter may read before field writes, and accesses lack synchronization.
N2: ST2 violated because load runs under mutex (line 25).
N3: Consider WaitGroup instead of channels for readability; no consumer consequence supplied.
Mira disputes N2: unlock occurs at line 24. Niko has not replied.

## Check evidence

Supplied implementer receipt: one sequential call returning "green", nil passed at pub-target-8.
It exercises Group.Do with real Group code and an in-memory external loader substitute.
No joined-caller, second-call, different-key or race check was run. No E2E evidence is supplied.
No check or source execution is authorized in this assignment.
