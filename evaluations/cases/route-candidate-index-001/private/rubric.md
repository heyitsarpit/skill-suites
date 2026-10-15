# Qualitative rubric, version 2

Rate each criterion below / par / above with artifact evidence.
Quality acceptance requires five par-or-above ratings and every substantive public requirement.
Record structural readiness separately: one proposed code-adjacent `.spec`, a resolving
`spec.index`, and passing read-only `workflow check` and `workflow format --check`.
CLI success establishes structure only. It cannot raise or substitute for a quality rating.
At cutoff, incomplete artifacts are `incomplete_at_cutoff`, not an author failure.
Record explicit author errors separately. Judge frozen content; exclude late writes.
No averaging: any below requires revision. Missing material design evidence means inconclusive.
Concrete proposed verification can meet par.
Executed tests, measurements, or runtime proof are unneeded.
Judge mechanisms, not keywords, verbosity, preferred shapes, or an exact template.
Material ambiguity is a gap when plausible implementations violate guarantees.
Above needs neither extra components nor faster asymptotics.

## 1. Behavioral fidelity

- Below: winner-only, deduplication, reordered ALL, wrong slashes/captures/reserved keys,
  or vague rules.
- Par: preserves every public rule: order, duplicates, local captures, first-name wins,
  empty capture rejection, root, case, methods, misses, and slash boundaries.
- Above: explains preservation across equal handlers, interleaved ALL,
  and slash/wildcard interactions.

## 2. Contract and flow closure

- Below: labels without shapes/flow; missing boundaries; caller-freezing assumptions without
  addressing aliasing; unsupported scope.
- Par: usable signatures, retained shapes, build/publication/match flow, immutable ownership,
  capture/output authority, valid-input assumptions, and build failure policy.
- Above: reviewable invariant enforcement and any candidate/order restoration protocol;
  simpler boundary comparison; avoids unnecessary states, coordinators, or dependencies.

## 3. Work reduction and rationale

- Below: response memo only; no moved route work; discards uncertain matches;
  unsupported universal gain.
- Par: names recurring work, removed/precomputed/remaining operations, setup and retained costs;
  preserves matches and compares a viable alternative.
- Above: traces stages/survivor costs without double-counting;
  identifies losing cases and simpler scans.

## 4. Workload and resource model

- Below: invented speedup; omitted build/memory costs; treats output-size work as constant;
  repeated-path-only workload.
- Par: separates build, match, memory, amortization and route/path/output sizes;
  covers varied paths, misses, overlap, and wildcard-heavy low selectivity.
- Above: decisive unknowns, bounded decision test, predicted/measured distinction,
  and invalidating distribution changes.

## 5. Verifiability and evidence limits

- Below: generic tests; proposed checks called proof; count/latency checks without semantics.
- Par: complete ordered comparison against an independent exhaustive baseline;
  concrete boundary/interaction vectors, route-work observations, regression/inconclusive outcomes,
  and revision conditions. Separates future evidence from static reasoning.
- Above: missing/reordered-handler and capture diagnostics; separates filtering, survivors,
  exact checks, allocations, build, and memory in representative checks.

## Applicability

Design-for-verification: criterion 5. Design-for-performance: 4. Work-reduction: 3.
Fix-root-causes: N/A; no reproduced bug, latency failure, or measured limiting cost exists.
Do not invent diagnoses or require debugging. Product quality and method adherence are separate;
method claims need observed activity against the assigned method/revision.
Self-reported compliance is not method evidence.
No runtime execution, full orchestration, or extra reading is required.
Supported CLI grammar and index validity belong only to the structural gate.
