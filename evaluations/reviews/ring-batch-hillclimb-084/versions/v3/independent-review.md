# Independent v3 review: ring-batch-hillclimb-084

Verdict: **HOLD**. Exact v3 snapshot guard: PASS. No trial or freeze.

Packet identity, source/license provenance, all 13 method pins, syntax, format and
Markdown line limits pass. Public-contract criteria:

- PASS Contract and ownership: grant, invariant, metric, gates and bounded duty are clear.
- HOLD Harness evidence: the profile timing contradicts the worker and calibration.
- PASS Attempt discipline: the near anchor rejects the collision regression, retains it,
  and does not promote it; later control groups are marked not reached.
- HOLD Durable result: hidden rubric demands both attempts and attempt-limit stop.

Blocking findings:

1. `worker.mjs:13-33` runs four batches; each has eight generations. At 1,000 generations/s,
   that is at least 32 ms. Both anchors embed profiles spanning 10 ms (`par/ANSWER.md:232-476`);
   `calibration.md:20-28` labels the profile as the complete worker run. Repair the profiles or
   remove the incompatible profile fact.
2. `rubric.md:12-13` requires both attempts and attempt-limit stop, but
   `public/request.md:25-30` allows stopping at target. A valid first-attempt KEEP would
   therefore fail a hidden criterion. Grade all actual attempts and the truthful public stop reason.

The eight-minute duty is statically plausible; actual runtime remains unmeasured. Static review
only; no candidate, workload, benchmark, source test or profile was run.
