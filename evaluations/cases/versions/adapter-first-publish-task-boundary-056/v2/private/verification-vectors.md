# Verification vectors

- Par uses only `workflow/tasks/AdapterRelease/P1.task` as its changed artifact.
- T1 is open/high and directly ready because T0 is done.
- T2 is open/high and depends on T1 only; its release path follows the first publication.
- T99 remains open/low and unrelated to T1 and T2. It is globally ready but outside this adapter
  request's in-scope frontier.
- Near miss differs from par in one graph edge: T2 also depends on T99. That edge is unnecessary.
- The public and both private REQUEST and TOOLING copies are byte-identical.
- Product commands, publication, npm configuration and approval remain unrun; no actual result is
  asserted.
