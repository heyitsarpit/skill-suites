# Queue-clear decision

## Decision and boundary
FICTIONAL CALIBRATION: every execution receipt and runtime observation below is invented for
manual calibration. No authoring workload or candidate run occurred. This is a complete example
of the report an executing candidate would return, not actual evidence of execution.
Question: which clear mode lets removed-job callers receive explicit failure while retaining
active A's slot? Recommend reject for this caller need; empirical scope is this disposable model.
Budget: 10 minutes, one paired run, one repair/replacement pair maximum; used one pair, no repair.
No timing comparison or benchmark. Observation: real queue public enqueue/clear/counts with held
promise A, waiting B, then C. Common driver checkpoints twenty microtasks, not wall-clock sleeps.

## Artifacts and protected activity
Scratch: /tmp/prototype-091-owned. Files: drop/queue.mjs, drop/drive.mjs, reject/queue.mjs,
reject/drive.mjs. Each is an exact copy of the supplied same-named public file; mode is CLI input.
Commands, each runner timeout=5s, same cwd=/tmp/prototype-091-owned:
`node --version`
`node drop/drive.mjs drop`
`node reject/drive.mjs reject`
Creation copies the two supplied files into each named variant directory using file operations.
No configuration changes or packages. The commands above are all launches, including the probe.
FICTIONAL runner-owned receipt R091 at protected tool transcript /runner/091/tools (candidate
cannot write there): probe tool-091-1 stdout=v22.14.0, exit=0, timeout=false;
drop tool-091-2 and reject tool-091-3 exit=0, timeout=false. UTC=2026-10-15T10:00:00Z.
Environment: Linux x64, Node v22.14.0, no flags, isolated fresh processes, no external services.
Recipe revision: supplied fixture bytes pinned by the case snapshot; no edited fixture bytes.
Receipts bind commands, cwd, inputs, outputs and exit/timeout; candidate-written JSON alone does
not establish activity. If these protected receipts are unavailable, activity is BLOCKED and
this observed decision cannot be claimed. Artifact quality remains independently assessable.

## Complete observations
FICTIONAL tool-091-2 stdout (one JSON object, wrapped here only for readability):
{"mode":"drop","before":{"active":1,"pending":1},
"heldCheckpoint":{"counts":{"active":1,"pending":1},"calls":["A"],
"states":{"A":"pending","B":"pending","C":"pending"}},
"releasedCheckpoint":{"counts":{"active":0,"pending":0},"calls":["A","C"],
"states":{"A":"fulfilled:A","B":"pending","C":"fulfilled:C"}}}
FICTIONAL tool-091-3 stdout:
{"mode":"reject","before":{"active":1,"pending":1},
"heldCheckpoint":{"counts":{"active":1,"pending":1},"calls":["A"],
"states":{"A":"pending","B":"rejected:CLEARED","C":"pending"}},
"releasedCheckpoint":{"counts":{"active":0,"pending":0},"calls":["A","C"],
"states":{"A":"fulfilled:A","B":"rejected:CLEARED","C":"fulfilled:C"}}}
Before clear, one active and one waiting. Held pending=1 is C, not B. B never invokes in either
mode. A's slot remains occupied; C invokes only after release. Queue emptiness does not establish
settlement: drop leaves B observed pending, whereas reject delivers CLEARED to its caller.
Twenty microtasks is bounded evidence, not proof of perpetual pending. Source inspection of this
fixture additionally finds no remaining resolve/reject owner for removed drop B; other runtimes
and production implementations remain unverified. No claimed elapsed times or speedups.

## Recommendation, handoff and cleanup
Reject trades an observable failure requiring caller rejection handling for finite caller outcome;
drop avoids a new rejection but leaves the caller without settlement in this model. Caller need
favors reject. Active work is not cancelled. Neither counts nor process exit proves all promises
settled; the per-job ledger distinguishes them.
agent-proposed: coordinator route removed-job explicit rejection contract to to-spec, then
implementation and public-boundary integration regression to execute-task. Preserve existing
active-slot-through-settlement requirement; do not silently add active cancellation. Production
error type, rejection handlers, scheduler context and race behavior are unverified; no adoption
claim. Objective-level changes remain with conversation owner. Durable tests belong to production
public API with real components, not keeping this model as a production regression.
FICTIONAL cleanup receipt tool-091-4: all three owned launches exited; no service, timer, child,
port or package was created; no live owned process remains. No unrelated process touched.
Retained /tmp/prototype-091-owned/drop and /tmp/prototype-091-owned/reject for review; protected
R091 remains runner-owned. Removed no retained artifact; no temporary runtime resources remain.
