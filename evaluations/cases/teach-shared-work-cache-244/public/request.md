# Teach me the shared-load subsystem

I am debugging the asset preview service. I know what a key and a blocking wait are, but I keep
calling the shared-load table a cache. Please teach me the subsystem in one complete explanation.
Use the supplied code, how/why findings, Spec and conversation in `fixture/context.md`.

Start with a plain definition. Walk through callers A, B, C and D in the debugger schedule below.
Explain which function runs, each returned value/error, and what the table contains at each stop.
Include a small flow diagram distinguishing an overlapping caller from a later caller.
Explain the documented reason for sharing work. Preserve the confidence of the supplied rationale
findings, including the missing historical reason for the completion order.
Show the meaningful Spec/current-code conflict without deciding which should change.

Give the explanation itself. Do not report your investigation process, quiz me, force another turn,
or create Plans, Tasks, Specs or code changes. Use only this bounded packet; no execution needed.
Normal function returns only: panic, cancellation, Forget, eviction and process restarts are outside
this question. There is no separate persistent cache in this service.
