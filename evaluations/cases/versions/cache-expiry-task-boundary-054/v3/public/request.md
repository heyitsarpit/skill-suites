# Record the Preview expiry Tasks

Use to-task to finish the existing Preview Epic from the agreed Plan. Read the Plan, current
Tasks and TOOLING.md. Return the complete changed Task file, the next Task and the in-scope
parallel frontier with blocker reasons.

Cover all three Plan outcomes with observable acceptance: get returns a value before its deadline
and misses at the exact deadline; has reports presence before the deadline and absence at the
deadline; and replacing an entry restarts its finite TTL from replacement time. The agreed
constructor clock callback, Date.now default and less-than-or-equal expiry boundary must be
observable in the acceptance.

Pair each behavior with its supplied future command, expected result and evidence file. TOOLING.md
provides no product source or test paths. Do not invent them; defer concrete product file paths
until the product checkout or implementation design establishes them. Use the supplied priorities
and relevant Plan references.

Write only workflow/tasks/Preview/P1.task. Preserve T0, T99, the active Epic and Plan. Do not add
Specs, change product code, install or run product tools. Product commands are future work. The
workflow CLI can format, validate and query these artifacts; report its actual observations
separately.
