# Trace forensics

**You own the diagnosis from the capture. Load, query, narrow, and attribute.** The supplied
artifact
is a fixed dataset; live reproduction is a different phase.

1. Identify format, capture conditions, revision, time range, and available symbols.
   Missing provenance limits attribution; record it instead of guessing a current source line.
2. Use [captured-artifact diagnosis](../../diagnose/references/captured-artifacts.md).
   Convert large data into a queryable shape using existing tools. Keep originals and location maps.
3. Narrow to the costly path, retained object, wait chain, or observed transition. Delegate bounded
   partitions when useful; inspect the decisive evidence yourself.
4. Map evidence through the capture's symbols and matching revision. Resolve missing symbols where
   possible. A frame without attribution remains an explicit gap.
5. Compare paired captures only under comparable conditions. State whether the result proves a
   mechanism, supports a hypothesis, or requires a live discriminating probe. Do not run that probe
   during an artifact-only request.
6. Return cited findings. If live diagnosis or repair was also requested, transfer the capture and
   uncertainty to Runtime forensics, Bug fix, or Perf issue without repeating settled analysis.

**Reply:** capture identity, queried finding, source attribution, confidence, derivatives, next
check.
