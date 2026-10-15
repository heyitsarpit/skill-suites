# Record the Preview expiry Tasks

Use to-task to finish the existing Preview Epic from the agreed Plan. Read the Plan, current
Tasks and TOOLING.md. Return the complete changed Task file, the next Task and the in-scope
parallel frontier with blocker reasons.

Reuse T1 as the clock owner. Make it the first complete get-expiry path: one controlled clock
must prove a fresh value before its deadline and a miss at the exact deadline. Then add separate
has-boundary and refresh acceptance Tasks. Both need T1's clock seam, but neither needs the other.
Do not add a clock-only Task or an arbitrary edge between those two acceptance Tasks.

Write only workflow/tasks/Preview/P1.task. Preserve T0, T99, the active Epic and Plan. Pair each
behavior with its check, name future product paths, commands, expected results and evidence files.
Use the supplied priorities and Plan references. Do not add Specs, change product code, install
or run product tools. Product commands are future work. The workflow CLI can format, validate
and query these artifacts; report its actual observations separately.
