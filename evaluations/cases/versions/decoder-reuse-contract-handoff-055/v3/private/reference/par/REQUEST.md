# Record decoder contract and caller Tasks

Use to-task to finish the active Decode Epic from the agreed Plan. Read the Plan, current Tasks,
interface note and TOOLING.md. Return the complete changed Task file, next Task, and in-scope
parallel frontier with blocker reasons.

Address the Plan outcomes for block decoding and preview use. Derive Task boundaries and ordering
from the current work, API readiness, and the paths and tests in the repository. Record the
observable decoder behavior and preserve the distinction between block Decode and stream Reader
APIs.

Only write workflow/tasks/Decode/P1.task. Preserve done T0, unrelated T99, the active Epic and
Plan. Pair each behavior with a future test path, command, expected result and evidence file. Use
the supplied priorities and Plan references. Do not change product code or Specs, install tools,
or run product tests. Workflow CLI commands may format, validate and query these artifacts; report
actual artifact observations separately from future product checks.
