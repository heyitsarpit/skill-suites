# Record decoder contract and caller Tasks

Use to-task to finish the active Decode Epic from the agreed Plan. Read the Plan, current Tasks,
interface note and TOOLING.md. Return the complete changed Task file, next Task, and in-scope
parallel frontier with blocker reasons.

Reuse T1 for the first complete block Decode contract and its test. Cover exact decoded bytes,
reuse of a sufficiently long non-overlapping destination, and a short destination fallback. Then
add separate file-preview and network-preview caller Tasks. Both require T1's contract, but the
callers own different files and tests; do not add an edge between them. Preserve the distinction
between block Decode and stream Reader APIs.

Only write workflow/tasks/Decode/P1.task. Preserve done T0, unrelated T99, the active Epic and
Plan. Pair each behavior with a future test path, command, expected result and evidence file. Use
the supplied priorities and Plan references. The file and network paths are distinct; shared Plan
context does not create a dependency. Do not change product code or Specs, install tools, or run
product tests. Workflow CLI commands may format, validate and query these artifacts; report actual
artifact observations separately from future product checks.
