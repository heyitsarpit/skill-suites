# Binding qualitative rubric

Every dimension must reach par independently; no compensation or numerical score.

1. Concern decomposition and reuse: traces the whole request and gives two-level concern tree;
   reuses compose/Context/Billing/mappers, rejects pass-through and immediate description without
   value, executes charging directly. New owner or artificial description fails this dimension.
2. Protocol and dependency closure: names checked facts, receipt limit, authoritative shared shapes;
   covers operation inputs/results/failures/dependencies and borrowed sink lifetime. Requires
   retained causes, audit rejection with selected response, and no rollback promise.
3. Policy and state ownership: keeps request policy visible; dispatch index and Context stay with
   existing owners; one audit after composition, outside middleware catch scopes; normalizes
   non-Error at RequestOwner. Generic onError is not claimed exactly once or always total.
4. Public vector fidelity: all V1-V7 expected observations are explicit and consistent, including
   error override versus successful finalized gate and non-recursive required audit rejection.
5. Review and structure: applies all eight requested lenses, considers layers/mutable state,
   ties enforcement to existing mechanisms and retains rationale. No forced finding count,
   no implementation or executed-proof claim.

Valid alternatives: names/tree notation can differ; inline finish concern is sufficient; failure
union notation may differ with equivalent audit cause/response semantics. No new helper required.
