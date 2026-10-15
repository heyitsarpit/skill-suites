# Scoped exploration plan

| Angle | Entry and files | Boundary and gap |
|---|---|---|
| Dispatch | run/enter; runner.mjs, routes.mjs | Handler next; locate rejection owner. |
| Unwind | outer/leaf, publish; routes.mjs, context.mjs | Returned values; recovery gate. |
| Failure | catch/recover; runner.mjs, routes.mjs | Error versus raw value; CONNECTION. |

The supplied D/U/E records cover these distinct angles. No workers were invoked here.

# Source-checked findings

Dispatch components are run and its enter closure in fixture/runner.mjs.
run enters slot 0; outer's next enters slot 1, where leaf runs.
The visited set retains slot 1, so D1 holds: another next rejects before invoking leaf again.
Files read: runner.mjs and routes.mjs. The boundary is the supplied handler list and next closure.
The rejection enters the try/catch surrounding outer, answering D's unresolved question.
An absent handler at slot 2 ends descent without publication; no external dispatcher is supplied.

Unwind components are outer/leaf in fixture/routes.mjs and publish in fixture/context.mjs.
leaf returns 'leaf'; enter(1) publishes it, then outer resumes after awaiting next.
outer returns 'outer', but finalized prevents ordinary replacement. U1 holds.
Files read: routes.mjs, context.mjs and runner.mjs to check recovery's publication flag.
The boundary is each frame's returned value entering publish. Undefined never publishes.
Recovery passes true to publish and can replace a finalized response, closing U's gap.
No ordinary-return rule establishes transport sending.

Failure components are enter's catch and recover in fixture/routes.mjs.
An Error records its message and awaits recover in the catching frame. E1 holds:
a raw string fails the instanceof check and is rethrown, including through the outer frame.
Files read: runner.mjs and routes.mjs. The boundary includes recover's promise and inspect's
promise.
Recovery failure could propagate outward; the supplied recover returns successfully.
CONNECTION remains unresolved: no adapter registration or response-sending code was provided.

# Synthesis ledger

D explains descent and retained slot identity; U explains reverse return flow and publication.
Together they show that repeat-next is rejected at entry, then caught in outer's handler frame.
E supplies the Error filter and recovery branch; U's gate allows that recovery to overwrite leaf.
A leaf Error is caught in enter(1), so next resolves and outer resumes normally afterward.
A raw throw propagates through both frames; outer's after event never runs.
The records are compatible distinct slices, not competing implementations or executed receipts.
These are source facts from the supplied modules. No Spec establishes an intended contract.
No execution observations are supplied. CONNECTION is a genuine missing link, not a proven adapter.

# Overview

inspect builds a fresh context and runs outer followed by leaf. Each handler may await next.
The runner publishes a handler's returned value while its frame unwinds.
Recovery is an explicit exception to the ordinary response-finalization gate.

# Key Concepts

The context holds events, response, finalized, and error. next enters the following slot.
visited prevents re-entry. recover converts Error objects into a response value.
A finalized context prevents normal replacement; recovery may still replace the response.

# How It Works

routes.mjs inspect constructs the context and handlers, then calls runner.mjs run.
outer records its before event and awaits next. enter(1) calls leaf.
On success, leaf publishes first. outer then records after and returns its own value.
context.mjs publish retains leaf because this second return is ordinary and finalized is true.

On repeat, outer reaches after before calling next again. enter rejects the already visited slot.
outer's surrounding runner frame catches that Error, records repeat-next, and awaits recover.
Recovery publishes recovered even though leaf already finalized the context.
On a leaf Error, enter(1) catches it before next resolves; outer therefore resumes after next.
A raw string skips recovery and rejects the inspect promise without returning the context.

```mermaid
flowchart TD
  I[inspect] --> O[enter outer]
  O --> N[next enters leaf]
  N --> L[leaf return or throw]
  L --> P[publish ordinary or recover Error]
  P --> A[outer resumes after next]
  A --> G[ordinary outer publication gate]
  A --> R[repeat next rejects; outer frame recovers]
  L --> T[raw throw rejects both frames]
  G -. CONNECTION unknown .-> W[transport sender absent]
```

Static predictions, not observed executions:

1. S resolves c. Events: outer:before, leaf, publish:leaf, outer:after.
   response=leaf; finalized=true; error=null.
2. R resolves c. Events: outer:before, leaf, publish:leaf, outer:after,
   recover:repeat-next, publish:recovered. response=recovered; finalized=true; error=repeat-next.
3. E resolves c. Events: outer:before, leaf, recover:offline, publish:recovered, outer:after.
   response=recovered; finalized=true; error=offline.
4. T rejects the string offline. Events: outer:before, leaf.
   Internal response=null; finalized=false; error=null.

R invokes leaf once. Its second next rejects before dispatch. Recovery cannot replace finalized
leaf; R therefore retains response=leaf.
E resumes outer, but outer's ordinary return cannot replace recovered.
T's caller receives a rejection with the string offline, not a returned context.
T's internal context has the state above; it is not exposed as the rejection value.

# Where Things Live

fixture/routes.mjs owns inspect and the concrete outer, leaf, recover handlers.
fixture/runner.mjs owns entry, the visited guard, per-frame catch, and unwind publication.
fixture/context.mjs owns fresh context state and the normal/recovery response gate.
fixture/explorer-records.md contains supplied fictional angle findings and the connection gap.

# Gotchas

Finalization blocks ordinary replacement but permits recovery replacement.
Repeated next does not replay leaf, and a caught Error does not necessarily reject inspect.
Raw throws bypass this fixture's Error recovery. No source proves a response reaches a wire.
No Spec, historical rationale, actual agent activity, or executed trace is available.
