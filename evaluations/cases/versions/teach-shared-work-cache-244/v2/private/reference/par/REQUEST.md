# Teach me the shared-load subsystem

I am debugging the asset preview service. I know what a key and a blocking wait are, but I keep
calling the shared-load table a cache. Please teach me the subsystem in one concise explanation.
Use the fictional code, fixed schedule, approved Spec, supplied source excerpt, and record notes in
`fixture/context.md`.

Give a plain definition and a five-row table for S1 through S5. For each stop, identify which
work functions ran, who returned and with what value/error, and the table's keyed record and
readiness. In S5, include D's completed error result and E's still-running load. Add a small flow
diagram that distinguishes an overlapping caller from a caller admitted after retirement.

Explain the supplied reason for sharing work, what the history fragments establish, and what
remains unknown about completion order. Explain the current-code/Spec disagreement without
choosing which should change. Keep the explanation to about 600 words; do not provide a method
report, quiz, follow-up turn, Plan, Task, Spec, or code change. Do not run or claim execution.

Normal returns only: panic, cancellation, Forget, eviction, and process restarts are outside this
question. There is no separate persistent cache in this service.
