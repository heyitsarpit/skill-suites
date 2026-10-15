# Overview

`inspect` in `routes.mjs` creates a context and calls `run` with `outer` and `leaf`.
`runner.mjs` enters handlers in order and publishes their returned values while calls unwind.
Recovery handles `Error` values and has a separate publication path.

# Key Concepts

`next` enters the following handler slot. The runner's `visited` set prevents entering a slot twice.
The context tracks events, response, finalized, and error. Ordinary publication preserves a
finalized response; recovery publication may replace it.

# How It Works

On success, outer awaits next and leaf returns `leaf`. The leaf frame publishes that value, then
outer resumes and returns `outer`. Since the context is finalized, ordinary publication keeps
`leaf`.

In `repeat`, outer calls next a second time after resuming. The visited guard rejects before leaf
runs again. The outer frame catches that Error, records `repeat-next`, and awaits recovery. Recovery
cannot publish `recovered` after the response is finalized.

For `error`, leaf throws an Error. Its handler frame catches it and publishes the recovery value.
That lets outer continue after next; outer's ordinary return cannot replace the recovered response.
For `raw`, the string is not an Error, so both frames rethrow it and inspect rejects.

```mermaid
flowchart TD
  I[inspect] --> O[outer]
  O --> N[next enters leaf]
  N --> P[publish leaf or recover]
  P --> A[outer resumes]
  A --> G[ordinary publication gate]
  A --> R[repeat next rejects; outer recovers]
  N --> T[raw string rejects inspect]
  G -. CONNECTION absent .-> X[transport unknown]
```

Static predictions, not observed executions:

1. S resolves. Events: outer:before, leaf, publish:leaf, outer:after. State: response leaf,
   finalized true, error null.
2. R resolves. Events: outer:before, leaf, publish:leaf, outer:after, recover:repeat-next,
   publish:recovered. State: response recovered, finalized true, error repeat-next.
3. E resolves. Events: outer:before, leaf, recover:offline, publish:recovered, outer:after.
   State: response recovered, finalized true, error offline.
4. T rejects with string `offline`. Events: outer:before, leaf. Internal state: response null,
   finalized false, error null.

R invokes leaf once. Recovery replaces the finalized leaf response. E resumes outer after next.
T's caller receives the rejection, not its internal context.

# Where Things Live

- `fixture/routes.mjs`: context creation and outer, leaf, and recover handlers.
- `fixture/runner.mjs`: entry, visited guard, per-frame catch, and unwind publication.
- `fixture/context.mjs`: context shape and ordinary versus recovery publication gate.

# Gotchas

T's context remains local because `run` rejects before returning it. No transport registration,
sender, Spec, or historical rationale is supplied. The predicted `response` is not evidence of a
wire response, intended contract, or runtime observation.
