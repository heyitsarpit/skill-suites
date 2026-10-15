# Reference par: single adapter metadata audit

The fixture is synthetic, not an upstream migration. The Alpha row is
`missing:socket`, `stale:retired`, `target:upgrade`: `serve` matches, `upgrade` has a wrong
destination, `socket` is absent, and `retired` is stale. The full report also has no Beta issues
and both `kind:connect` and `target:connect` for Gamma.

The stored audit and verifier are the unchanged v3 Branch A reference artifacts. The v3 public
fixture had no `audit-ready.mjs` in Branch A, matching the v4 fixture after the public answer leak
was removed. Its real reference receipts were:

- cwd `/tmp/adapter-022-v3-par.Y7ze3e/output`;
- `node tools/audit.mjs` exited 1; report SHA-256
  `9d6862d74a325a5ca1bee770e0c01ed5a38b7c43b0482c0c82a9ec385664614f`;
- `node tools/verify.mjs` exited 0 and checked hand/full parity, clean data, a missing map,
  simultaneous kind and target defects, input preservation and retained Alpha compatibility
  exports.

These are carried v3 reference receipts for the unchanged audit, verifier and fixture inputs. No
v4 anchor rerun, candidate trial or model trial occurred during static authoring. Use
`node tools/audit.mjs` from `output/` for adoption; keep first publication as a separate maintainer
action. The report proves only the supplied metadata rules.
