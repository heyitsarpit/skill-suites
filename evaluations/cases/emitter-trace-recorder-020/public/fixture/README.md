# Fixture setup and existing tools

Requires Node 22 or newer. No packages, network, installation or product checkout needed.
Work from this fixture root after copying the entire public/fixture directory to a scratch folder.
Run existing check: `node smoke.mjs`. It checks one delivery only, prints one status line, and has
no named trace recorder, scenario parser or persisted replay evidence. Inspect it before deciding
whether it suffices. No other tool is installed in this fixture.

`bus.mjs` owns synchronous delivery. `adapter.mjs` exports `createAdapter()` with `on`, `off`,
`emit`. Callbacks receive `(event, payload)`. Always drive that adapter; do not replace the bus.
Ordinary listeners are copied before their phase; wildcards are copied after ordinary callbacks.
Registration appends, including duplicates. Off removes the first matching registration only.
Unknown removal is harmless. Ordinary and wildcard phases preserve registration order.
Callback throws abort delivery; scenario grammar has no throw actions or nested emits.

## Scenario grammar

Input is JSON with exactly `id`, `handlers`, `registrations`, `steps`.
An id is 1-32 ASCII letters, digits or hyphens. At most 16 unique handler ids.
Each handler has exactly `id`, `actions`; at most eight actions per handler.
Each action has exactly `op`, `event`, `handler`; op is `on` or `off`, target handler must exist.
Each registration has exactly `event`, `handler`; at most 32 initial registrations.
Each step has exactly `event`, `payload`; between one and 16 steps.
Events are 1-32 ASCII letters, digits or hyphens; `*` is allowed only in registration/actions.
Payload is a JSON scalar: string, finite number, boolean or null. Missing payload, undefined,
objects, arrays and symbols are excluded. Handler names identify stable callback functions.
Each delivery records first, then executes that handler's actions in listed order, every time.
No source code, eval, recursion, timers or arbitrary callback actions are permitted.
A scenario may deliver at most 256 callbacks; exceeding the bound fails without writing a trace.
Reject all invalid input before bus creation. Error is nonzero exit and no output replacement.

## Trace and rerun contract

Each replay returns exactly `{scenario, deliveries}`. A delivery has exactly `seq`, `step`,
`event`, `handler`, `payload`. Seq starts at one PER scenario PER replay; step is one-based.
Payload and event are the callback arguments. Wildcard handler ids identify their registrations.
JSON object key order is irrelevant; arrays, scalar values and all fields must compare exactly.
Each replay uses a fresh adapter and callback registry. No state survives into another replay.
A utility exports `replay(scenario)` and has a CLI accepting output path then scenario paths.
CLI output is `{runs: [batch, batch]}`: two replays of every scenario in the SAME process.
Both batches must be deeply equal; run one also equals the independently hand-derived traces.
The output path must be under fixture-root `evidence/`, be a flat file ending in `.json`, and be
replaced safely.
Run failure preserves existing evidence. No writes outside tools/ or evidence/ are authorized.
