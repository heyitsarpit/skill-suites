# Runtime forensics

**You own the live diagnosis. Capture the signal and prove its mechanism.** The deliverable is
causal evidence, not an unrequested production patch.

1. Name the symptom, revision, running instance, workload, and observation that matters.
   Resolve the matching UI, CLI, service, or library surface and owned test state.
2. Use [diagnose](../../diagnose/SKILL.md) in live mode. Capture a profile, heap, trace, or blocked
   state appropriate to the symptom. Label instrumentation overhead and incomplete access.
3. Reduce large artifacts through bounded inspection. Keep pivotal evidence and source attribution
   in the coordinator's context; preserve original captures.
4. Test the strongest mechanism with a discriminating probe in an owned disposable environment.
   Distinguish a hot frame, retaining path, or temporal correlation from a demonstrated cause.
5. Return the diagnosis and next observation if inconclusive. Clean up owned instrumentation and
   processes. Preserve revision-bound evidence before removing temporary state.
6. For an already-authorized repair, carry evidence to [Bug fix](bug-fix.md) or
   [Perf issue](perf-issue.md). Otherwise stop at findings.

**Reply:** signal, mechanism or hypothesis, decisive observation, source, capture paths, and
limitations.
