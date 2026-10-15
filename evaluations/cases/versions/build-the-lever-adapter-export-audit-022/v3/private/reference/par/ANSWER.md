# Reference anchor: proportional adapter audit

The fixtures are synthetic. They adapt the stated metadata rules; they do not reproduce an
upstream migration or establish package readiness. Node v24.21.0 was used.

Branch A needs a new audit: `list.mjs` only prints names, while `inventory.mjs` supplies bounded
records. Branch B already has a complete final audit, so I reuse `audit-ready.mjs` unchanged. I
read alpha's manifest first: `serve` matches, `upgrade` has the wrong target, `socket` is absent,
and `retired` is stale. The independent row is `missing:socket`, `stale:retired`, `target:upgrade`.
The independent full oracle also requires both `kind:connect` and `target:connect` for gamma.

Actual receipts, from fresh copies of the public fixture:

- Branch A cwd: `/tmp/adapter-022-v3-par.Y7ze3e/output`.
- Branch B cwd: `/tmp/adapter-022-v3-par-b.oB3Vbh/output`.

| Command | Branch A exit | Branch B exit |
| --- | --- | --- |
| `node list.mjs` | 0 | 0 |
| `node tools/audit.mjs` / `node audit-ready.mjs` (twice) | 1 each | 1 each |
| `node tools/verify.mjs` / `node tools/verify-reuse.mjs` | 0 | 0 |
| `cmp ../report.first.json evidence/report.json` | 0 | 0 |
| `cmp ../inputs.before ../inputs.after` | 0 | 0 |

Each audit exits 1 because the fixture has gaps. Each verifier checks hand/full oracle parity,
clean data, an absent beta compatibility map, simultaneous beta kind/target defects, unchanged
inputs and retained alpha compatibility exports. The report SHA-256 is
`9d6862d74a325a5ca1bee770e0c01ed5a38b7c43b0482c0c82a9ec385664614f` in both branches. The
input hash lists covered adapter and compatibility files, inventory, listing, and both oracles;
Branch B also included `audit-ready.mjs`. Both report and input comparisons returned 0.

The anchor retains independent `hand-alpha.json`, `expected.json` and `report.json` under each
branch. These receipts are real runs of the synthetic fixture, not evidence about upstream
packages or release readiness. Adopt A with `node tools/audit.mjs` from its output root; adopt B
with `node audit-ready.mjs`. Keep its verifier and oracles beside the audit. Package publication
remains a separate maintainer action.
