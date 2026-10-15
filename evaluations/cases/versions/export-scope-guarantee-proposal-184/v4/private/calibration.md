# Complete fictional calibration

The public REQUEST and both query-output copies instantiate every command and input. The par
answer instantiates the complete bounded handoff. No candidate, fixture or workload was executed.

| Anchor | C1 | C2 | C3 | C4 | C5 | Verdict |
|---|---|---|---|---|---|---|
| par | par | par | par | par | par | pass |
| near-miss | par | par | below | par | par | fail |

The sole near-miss defect is the missing `agent-proposed:` marker on the proposed authority
invariant, identified in this anchor as @spec.ReportExport.I1. The proposed requirement
@spec.ReportExport.R3 and all other answer content agree. Marking the requirement does not
mark a separate invariant. C3 and V3 follow these obligations under the stable IDs used in
the handoff; no specific new ID labels are required. Both anchors preserve
D3/R1/R2, permit provisional work within agreed intent, leave implementation and final-snapshot
tests open, and avoid claiming human acceptance. A human-approval prerequisite for that provisional
work would fail C3/C5; explicit commitments still bind.

Both answers include a concrete mixed-workspace scope check, which meets C5. Their forged-input
probe is optional and is not required for par.

Valid alternatives include scoped DataStore authority with an authenticated scope protocol,
ExportService boundary validation, or a structured complete handoff. Each must preserve
containment, proposal status, owner serialization and open checks. Fictional anchors establish no
empirical capability or model-performance result.
