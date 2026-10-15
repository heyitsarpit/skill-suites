# Snapshot decision record

FICTIONAL CALIBRATION ONLY. Artifacts are authored; all receipts and observations below are
invented examples, not executed authoring evidence. Actual candidate activity requires protected
captures or BLOCKED. Quality and activity are separate gates.

## Q: Question and instrument
Question: does wildcard registration inside typed dispatch observe this event? Product preference
is unresolved. Two viable designs: phase copies each list immediately before that phase; global
copies both at emit entry. Both preserve typed order, wildcard order, per-list removal stability,
and exception propagation. Budget 10 minutes, one paired run, at most one repaired pair; fictional
usage one pair, no repairs. No independent design needed for this bounded two-policy probe;
if broader independent designs would improve comparison, return arena need to coordinator.

## A: Runnable artifacts and commands
Owned scratch /tmp/prototype-093-owned contains phase/emitter.mjs, phase/drive.mjs,
global/emitter.mjs, global/drive.mjs. Exact review copies are in fictional/phase and
fictional/global beside this answer. Each variant has a separate owned map in a fresh process.
emitter.mjs SHA256=28c3727b7b8275a3cceab3095f620f79f0330fc1c1affb7afba6c20917e475de
drive.mjs SHA256=1af20a8870ceec52d298e21260434955fc74a5bf4fc04fe7b7449731033d2b3a
Both variants use identical file bytes and different explicit CLI modes; these are distinct
executable snapshot policies, not two labels for one behavior.
Copy each reviewed pair into its named scratch directory using file operations.
All launches, runner timeout 5 seconds each, cwd=/tmp/prototype-093-owned:
`node --version`
`node phase/drive.mjs phase`
`node global/drive.mjs global`

## R: Protected observation record
FICTIONAL protected /runner/093/tool-transcript receipt R093 binds the above ordered launches,
file hashes, inputs, cwd and output. Candidate cannot write this path. UTC=2026-10-14T22:50:00Z;
Linux x64, Node v22.14.0, no flags/dependencies/services. Probe T1 stdout=v22.14.0, exit=0,
timeout=false. T2 phase and T3 global exit=0, timeout=false, complete stdout follows.
Without actual independent captures, report BLOCKED; this fictional record proves no activity.

## O: Complete stdout and interpretation
T2 stdout:
{"mode":"phase",
"traces":{"add":["typed:1",
"old:x:1",
"late:x:1",
"typed:2",
"old:x:2",
"late:x:2"],
"remove":["typed:1",
"typed:2"],
"typed":["typed:1",
"second:1",
"old:x:1",
"typed:2",
"old:x:2"],
"wild":["typed:1",
"mutator:x:1",
"old:x:1",
"typed:2",
"mutator:x:2"],
"throw":["typed:1",
"error:STOP",
"typed:2",
"error:STOP"]}}
T3 stdout:
{"mode":"global",
"traces":{"add":["typed:1",
"old:x:1",
"typed:2",
"old:x:2",
"late:x:2"],
"remove":["typed:1",
"old:x:1",
"typed:2"],
"typed":["typed:1",
"second:1",
"old:x:1",
"typed:2",
"old:x:2"],
"wild":["typed:1",
"mutator:x:1",
"old:x:1",
"typed:2",
"mutator:x:2"],
"throw":["typed:1",
"error:STOP",
"typed:2",
"error:STOP"]}}
Add discriminates current-event delivery: phase includes late:x:1; global excludes it but both
include late:x:2. Remove discriminates current-event retention: phase removes old before wildcard
lookup; global retains old:x:1 from its entry snapshot. Typed removal still calls second:1;
wildcard removal still calls old:x:1 in both, then excludes removed listeners next event.
Throw aborts before wildcard delivery in both and propagates STOP caught by the driver twice.
Source fact: M1 performs wildcard lookup only after typed callbacks; this is phase behavior.
No timings, speedup, visual inspection or persistent-resource claims follow from these traces.

## D: Decision and production handoff
Conditional recommendation: choose phase if same-event late audit registration is desired;
choose global if late audit listeners must observe the current event. Phase retains M1 behavior;
global supplies one entry membership boundary but changes observable compatibility. Human chooses
product preference; no adoption authorized. agent-proposed: coordinator route that selected
membership guarantee and verification obligation to to-spec, then production implementation and
public-boundary regression to execute-task. Preserve ordered dispatch and exception behavior.
Production wrappers, nested events, symbol event keys, concurrent integrations and real callers
remain unverified. These disposable instrument checks are not durable production tests.

## C: Cleanup
FICTIONAL T4 runner receipt: T1/T2/T3 exited; no child process, timer, port, server or package was
created; no owned process remains. On timeout/interruption the runner kills and reaps each owned
launch before returning; no unrelated process touched. Retained /tmp/prototype-093-owned for
review; no temporary runtime resources remain. Protected R093 remains runner-owned.
