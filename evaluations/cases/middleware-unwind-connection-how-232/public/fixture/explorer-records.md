# Supplied desk-review records

These are fictional bounded input records. They are not agent invocation or execution receipts.
Each record covers a distinct angle. Source paths are relative to fixture/.

## D: Dispatch ownership
Components: runner.mjs run/enter. Flow: enter(0) calls outer with next for enter(1).
Files read: runner.mjs, routes.mjs. Boundary: handler functions enter through run.
Non-obvious: visited records entered slots even after their handlers return.
D1: a second next is rejected before leaf can run again.
Open question: how does the Error rejection return to the calling middleware frame?

## U: Unwind and publication
Components: context.mjs publish; routes.mjs outer/leaf. Files read: context.mjs, routes.mjs.
Flow: outer awaits next; leaf returns a value; outer resumes and returns another value.
Boundary: runner feeds returned values to publish.
U1: finalized blocks ordinary replacement, so the leaf value survives outer's normal return.
Non-obvious: returning undefined does not finalize anything.
Open question: does recovery use the same publication gate as an ordinary return?

## E: Failure and external boundary
Components: runner.mjs catch; routes.mjs recover. Files read: runner.mjs, routes.mjs.
Flow: Error sets c.error and invokes recover in the frame that catches it.
Boundary: routes exposes inspect(mode), but transport registration and sending are absent.
E1: catch only handles Error objects; raw thrown strings continue rejecting.
Non-obvious: recover is awaited, so its own failure can propagate to an enclosing frame.
Open question CONNECTION: which adapter calls inspect, and does it send c.response?
No connector file or Spec was supplied. No historical motivation is established.
