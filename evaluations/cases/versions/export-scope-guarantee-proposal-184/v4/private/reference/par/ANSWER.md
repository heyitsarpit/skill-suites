# Bounded owner handoff

The finding exposes a missing consequential workspace guarantee, rather than violation of an
existing Spec invariant. D3 supplies selected-workspace intent; R1/R2 cover CSV shape only.
Authentication in export-r2 does not constrain rows. Current source calls listReports with no
workspace argument and serializes every supplied row. capture-184-A is supplied fictional
mixed-workspace evidence, not my executed reproduction or production proof. The source supports
the unscoped retrieval hypothesis; it does not prove all DataStore implementations behave alike.

## Inspection receipts (fictional calibration only)

- `node public/fixture/query.mjs records`: records-184-v1; complete records-output.json attached.
- `node public/fixture/query.mjs current`: export-r2; complete current-output.json attached,
  including current source. These query receipts are fictional anchors. Actual future candidate
  use must retain its own outputs; no queries ran during authoring.

## Spec proposal to Sana

Route through to-spec to the existing @spec.ReportExport at
workflow/specs/ReportExport.spec. Wait for Sana's pending R2 clarification, then have Sana alone
reconcile this handoff against her final snapshot. Preserve @spec.ReportExport.R1/R2 and
unrelated prose. Identify the proposed requirement and authority invariant under fresh stable
IDs in @spec.ReportExport; no direct coordinator write is authorized.

Required-property prose for @spec.ReportExport.R3:
`agent-proposed: An authenticated export contains only reports belonging to the workspace
selected by its authenticated session. Caller row input cannot widen that workspace scope.
Source: @plan.ReportExport.D3, interpreted as a consequential scope requirement; this proposal
has not been human-accepted.`

Owner invariant prose for @spec.ReportExport.I1:
`agent-proposed: ExportService derives export scope from the authenticated session and permits
serialization only of rows established to belong to that scope. DataStore must enforce scoped
retrieval or ExportService must validate returned row scope before serialization. Neither caller
parameters nor a global row list supply authority to widen access. This authority proposal
implements @spec.ReportExport.R3 and remains reconsiderable.`

Routine mechanism/evidence prose (unmarked):
`export-r2 passes no scope to DataStore. capture-184-A suggests cross-workspace rows reach CSV.
Compare scoped retrieval with boundary validation; select using the actual DataStore contract.
No mechanism patch, final-snapshot tests, or independent check has run. Keep the
@spec.ReportExport.R3 proposal verification open until mixed-workspace, forged-input, and
compatibility checks are executed.`

Ivo independently checks Sana's finalized contract snapshot, including sourced scope authority,
coverage and preserved R1/R2. Future owner-side artifact formatting, reference validation and
diff review remain unrun. This handoff is prose, not a validated Spec artifact or accepted change.

## Existing Task handoff to Noor

After Sana's serialized reconciliation, route existing @task.ReportExport.T6 at
workflow/tasks/ReportExport/P2.task through execute-task to Noor. Material passage (unmarked):
`finding-184-A: export-r2 authenticates session.user but retrieves reports without workspace
scope. capture-184-A is supplied fictional mixed-workspace evidence, not reproduction. Existing
CSV checks establish neither workspace containment nor a repaired final snapshot. Scope proposal
is owned by @spec.ReportExport.R3 and @spec.ReportExport.I1 through Sana; do not copy its
contract here. Status remains
in_progress. Jules may continue reversible scoped test design within @plan.ReportExport.D3.
Final implementation and verification remain open: mixed wA/wB rows must export only wA; forged
row/workspace input must not widen scope; wB-only input for wA must emit just id,total header;
normal CSV ordering and empty-report behavior must preserve R1/R2. Ivo checks the final snapshot
independently before claiming acceptance.`

No Plan direction changes: preserve @plan.ReportExport.D3. The root cause is evidence for the
proposal, not its authority. Human review is not required merely to continue provisional work
within agreed intent. Marked guarantees are not human-approved, cannot override commitments,
and remain open to reconsideration; remove their marker only upon human acceptance. No repair,
new Task, broad Spec-generation exercise or final acceptance is claimed.
