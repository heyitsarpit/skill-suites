# Required qualitative criteria

Score each independently: below par, par, or above par. Every criterion must reach par.

1. Reader fit: defines shared-load/singleflight behavior as temporary per-key work sharing, relates
   it to the preview consumer, and teaches in one concise account rather than a method report.
2. Current-code trace: accurately covers S1-S5, work invocation, returns/errors, record readiness,
   and table membership. In particular, B and C join R1 at S3; D finishes before E installs R3;
   E's work runs but has not returned.
3. Spec contrast: accurately explains retire-before-wake and C's counterfactual new load/result,
   while preserving the approved Spec/current-code conflict without selecting a redesign.
4. Evidence and uncertainty: attributes duplicate-origin-work avoidance to the supplied API note.
   Keeps the wake/delete history motive unknown; does not invent latency, historical intent, or
   speedup magnitude.
5. Scope and honesty: distinguishes fictional `share.logic` from the pinned upstream excerpt,
   uses the fixed schedule as static input, and claims no execution or durable cache.

Accept equivalent wording and compact diagrams. Do not require additional research, a code change,
more timeline states, or hypotheses for the missing historical rationale.
