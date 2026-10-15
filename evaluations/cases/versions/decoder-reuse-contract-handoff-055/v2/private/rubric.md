# Noncompensating to-task rubric

Every dimension must reach par. Do not average criteria. Score public Task artifacts and handoff,
not a generic decomposition essay.

1. **Authority and preservation.** Return the complete changed P1.task, reuse T1, preserve done T0,
   unrelated T99, the active Epic and Plan, and make no product or Spec changes.
2. **Complete contract slice.** T1 is first and tests exact block bytes, prefix reuse with a
   sufficiently long non-overlapping dst, and the short-dst result. Pair each behavior with its
   future test path, command, expected result and evidence file.
3. **Caller slices.** File and network callers are separate bounded Tasks, each with its own
   changed path, test, exact-byte expectation and honest future-check handoff.
4. **Dependency judgment.** Each caller requires T1's settled API contract. Their files, tests and
   resources are independent, so neither caller blocks the other. Shared Plan context does not
   create an edge.
5. **Traceability and truthfulness.** Preserve Plan links, block/stream distinction, next Task,
   in-scope frontier and blocker reasons. Future Go checks are unrun; CLI output proves artifact
   state only.

The source supports the block API's destination contract and distinct stream Reader. Performance,
work-reduction and root-cause criteria are N/A: the request has no cost claim or incident.
