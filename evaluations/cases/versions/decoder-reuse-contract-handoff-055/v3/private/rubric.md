# Noncompensating to-task rubric

Score the complete changed Task artifact and its readiness handoff. Every dimension must reach par.
Accept equivalent graphs that satisfy the public outcomes and use only dependencies supported by
available evidence. Do not grade literal wording unless the public request requires it.

1. **Authority and preservation.** Return complete `P1.task`; retain T1, done T0, unrelated T99,
   the active Epic and Plan. Change no other artifact, product code, or Spec. Keep known priorities.
2. **Block Decode contract.** Cover exact block bytes, nil destination support, prefix reuse when
   `len(dst)` is sufficient, short-destination allocation, and non-overlapping unchanged input.
   Keep block Decode separate from stream framing. Pair each behavior with a future test path,
   command, expected result, and evidence file.
3. **Caller outcomes.** Address both file and network preview outcomes. Use block Decode for block
   input, retain encoded input, and test exact preview bytes. Give each outcome a future test path,
   command, expected result, and evidence file. The fixture lacks caller source files, so do not
   claim source ownership or resource independence from the supplied paths alone.
4. **Task boundaries and dependencies.** Preserve the existing T1 assignment and satisfy O1-O3.
   Separate or group caller outcomes when the scope is bounded and justified. A caller using the
   agreed Decode contract may depend on that contract being established. Shared Plan context alone
   does not establish a caller-to-caller prerequisite. Accept other boundaries when their evidence
   and blocker rationale are explicit. Do not describe graph readiness as proof of conflict-free
   parallel work.
5. **Traceability and truthfulness.** Link relevant Plan decisions and outcomes. Report the actual
   next Task, in-scope graph-ready frontier, and blocker reasons from CLI observations. Keep T99
   outside the requested slice. Product Go checks remain future work; CLI evidence proves artifact
   state only.

Public basis: `public/request.md`, `public/repository/workflow/plans/Decode.plan`,
`public/repository/workflow/tasks/Decode/P1.task`, `public/repository/src/decoder/decode.go`, and
`public/repository/TOOLING.md`. Performance and root-cause criteria are not applicable: no cost
claim or reproduced incident is supplied.
