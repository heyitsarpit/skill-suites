# Public vectors and entailment

- Alpha: `missing:socket`, `stale:retired`, and `target:upgrade`.
- Beta: clean; adapter and core version differences create no issues.
- Gamma: `kind:connect` and `target:connect` both appear.
- A clean inventory has an empty issue list for every adapter.
- If Beta has both a wrong kind and destination, both issue strings appear.
- The audit does not mutate the inventory or compatibility modules.
- CLI output is `evidence/report.json`; the intentional gaps produce exit 1.
- No report establishes upstream runtime equivalence or release readiness.

The private oracles follow the README and request. The synthetic fixture makes no upstream
behavior claim. Historical reference receipts are identified by their original run paths; they are
not candidate or model trial evidence.
