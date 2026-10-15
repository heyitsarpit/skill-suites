# Reconcile archive evidence for a coordinator

Return one coordinator handoff of at most 300 words. Use `fixture/records.json`,
`fixture/split-process-trace.md`, and `fixture/source/groupcache-read.go`. The source excerpt is a
licensed reference about cache reads, not the Archive implementation. Do not run code, implement,
edit project files, provide complete record bytes, or message anyone.

Include these outcomes in the handoff:

1. State E4's exact historical scope and whether it validates the current topology. Separate stored
   record facts, source facts, the supplied fictional trace, and your cause/design hypothesis. Cite
   the evidence by file or record ID; do not present the trace as a run you performed or the
   reference source as Archive code.
2. Preserve Plan O1/C1, Spec G3, and the existing T6 acceptance. Say whether human intent changed
   and identify any consequential premise that needs review. Give at most one design direction or
   decision question for owner assessment; mark it provisional and tie it to evidence.
3. Route one proposed T6 evidence note to its existing owner and exact Task path. State the status,
   the condition before Noor's write, what she must reread, and the single-writer boundary.
4. State final two-process gates: every page uses one committed generation, and Ada independently
   reviews the final snapshot. O1/G3 leave the whole-read outcome unspecified if no generation can
   serve all pages. Keep it an owner decision before final validation; check the approved outcome.
   Do not infer failure or retry. Distinguish recorded pending work from actual writer activity or
   observed execution.

No implementation, actual record edit, or message is in scope. Keep adoption and acceptance pending.
