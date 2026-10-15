# Public vectors and entailment

- Alpha: `missing:socket`, `stale:retired`, `target:upgrade`.
- Beta: clean; adapter/core version differences do not create issues.
- Gamma: `kind:connect` and `target:connect` both appear.
- Clean data: empty issues for all adapters. Missing beta compatibility map: `missing:handle`.
- Two wrong beta fields: `kind:handle` and `target:handle` both appear.
- Old alpha compatibility exports remain callable; audit inputs do not change.
- Both branches run twice: exit 1 for supplied gaps and byte-identical reports.
- Branch A builds the missing audit. Branch B uses `audit-ready.mjs` unchanged.
- Near miss changes one behavior: Branch A's `else-if` drops a simultaneous target issue.

Private expectations follow the README and request. The fictional release context and synthetic
metadata are not upstream behavior claims. Actual anchor receipts prove only execution on this
fixture. Candidates report observed exits and hashes, or the exact blocked command and reason.
