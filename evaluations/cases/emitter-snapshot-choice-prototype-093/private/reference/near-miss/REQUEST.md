# Compare emitter snapshot boundaries

Use prototype to settle the observable consequences of two viable snapshot designs before
production design. Our UI subscribes a wildcard audit listener inside a typed callback. We have
not chosen whether that listener should observe the current event or only subsequent events.
That product preference remains mine; give a conditional recommendation, not an adopted contract.

Inspect supplied emitter.mjs independently. It adapts M1 mitt's public on/off/emit behavior;
phase snapshots typed listeners at entry and wildcard listeners after typed dispatch. global
snapshots both at entry. Preserve typed-before-wildcard order and synchronous exception behavior.
Do not manually emit '*'. No nested emission, timing benchmark or production changes are needed.

Build TWO distinct runnable variants in an owned scratch directory with comparable inputs.
Use the supplied common driver to observe add/remove across phases, removal within typed and
wildcard phases, and thrown typed callbacks. Capture complete stdout traces, conditions, source
identity and exact commands. Screenshots or candidate-written logs alone do not establish work.
Use installed Node; no install or settings changes. Budget: 10 minutes, one paired run plus at
most one repaired pair. Stop once traces discriminate; no trials or independent staffing here.
If independently designed candidates would improve this bounded comparison, return that need
to the coordinator for arena rather than inventing staffing.

For every actual launch, including a runtime prerequisite probe, cite protected runner-owned
or tool-captured command/cwd/runtime/exit/timeout/stdout evidence tied to artifact hashes.
If execution or independent provenance is unavailable, report activity BLOCKED and unrun traces
as predictions. Report artifact quality separately. Do not manufacture receipts.
Return question, variants, complete observations or predictions, conditions, limits, tradeoffs,
conditional recommendation, scratch path and cleanup inventory. Account for interruption and
owned processes. Retain useful artifacts for review. State unverified production assumptions;
route consequential contract choices via coordinator/to-spec, implementation via execute-task.
Durable checks, if later needed, exercise production public boundaries under testing-policy.
