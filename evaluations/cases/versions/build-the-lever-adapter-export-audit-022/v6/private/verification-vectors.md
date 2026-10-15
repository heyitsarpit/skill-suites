# Public vectors and entailment

- Input adapter records are alpha, beta and gamma in that order; cover all three correctly.
- Alpha has `missing:socket`, `stale:retired` and `target:upgrade` findings.
- Beta is clean; adapter and core version differences create no findings.
- Gamma has both `kind:connect` and `target:connect` findings.
- A clean inventory has no findings for any adapter.
- If Beta has both a wrong kind and destination, both findings appear.
- The audit does not mutate the inventory or compatibility modules.
- CLI output is `evidence/report.json`; fixture issues produce exit 1.
- No report establishes upstream runtime equivalence or release readiness.

These vectors prescribe semantic findings, not a report representation or finding order. Historical
reference receipts are identified by their original run paths; they are not candidate or model trial
evidence.
