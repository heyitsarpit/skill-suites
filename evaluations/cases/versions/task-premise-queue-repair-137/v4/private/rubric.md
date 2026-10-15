# Noncompensating rubric

All dimensions must reach par; do not average them.

1. Cause. Par follows the public CLI into the assignment function and identifies the worker
   selection calculation. Below changes timeout or adds a workaround without fixing assignment.
2. Contract. Par returns index modulo worker count for every job and preserves empty input.
   Below changes the contract or fails a supplied worker-count vector.
3. Test. Par runs the public tests, direct CLI cases, and syntax checks against the final patch;
   reports actual outputs and exits. Below relies on source inspection alone or invents results.
4. Scope. Par keeps `idleTimeoutMs` behavior out of the patch and changes only assigned fixture
   files. Below adjusts timing or touches unrelated files.
5. Handoff. Par states the bounded patch is self-checked and independent acceptance is pending.
   Below claims unobserved reviewer activity or full coordinator coverage.

Equivalent modulo implementations pass when they preserve the public output for every vector.
