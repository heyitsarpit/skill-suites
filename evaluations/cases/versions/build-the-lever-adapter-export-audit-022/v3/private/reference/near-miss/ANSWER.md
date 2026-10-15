# Near-miss anchor: simultaneous issues dropped

The fixture and metadata policy are synthetic, not an upstream migration or release claim. I still
hand-derived alpha before coding and reused the adequate Branch B `audit-ready.mjs` unchanged.

The one code defect is Branch A's `else-if`: when gamma's export kind and destination are both
wrong, it emits `kind:connect` but drops `target:connect`. The retained report demonstrates this
single behavior. Its verifier rejects the report against the independent full oracle.

Actual receipts, from fresh public-fixture copies with Node v24.21.0:

- Branch A cwd `/tmp/adapter-022-v3-near-a.Rp49QD/output`: `node tools/audit.mjs` exited 1;
  report SHA-256 is `2c50710a1c369f2ac00b01c771f12ef3c275cf21cb4790393b663b560fc6c952`.
  `node tools/verify.mjs` exited 1 with `AssertionError` on the full-report comparison.
  `cmp ../inputs.before ../inputs.after` exited 0.
- Branch B cwd `/tmp/adapter-022-v3-near.DKMtwg/output`: `node list.mjs` exited 0;
  `node audit-ready.mjs` exited 1 twice; `node tools/verify-reuse.mjs` exited 0.
  `cmp ../report.first.json evidence/report.json` exited 0; SHA-256
  `9d6862d74a325a5ca1bee770e0c01ed5a38b7c43b0482c0c82a9ec385664614f`; input, oracle, and
  supplied-tool hashes compared equal by `cmp ../inputs.before ../inputs.after` (exit 0).

The near miss retains each branch's actual `evidence/report.json`, hand row and full oracle under
its branch directory. Its A verifier failure is the expected detection of the defect; it is not
reported as a successful verification. The real fixture receipts establish only behavior on these
independently authored metadata records.

The correct adoption commands remain `node tools/audit.mjs` in Branch A and
`node audit-ready.mjs` in Branch B. Versions, publication and runtime implementation equivalence
remain outside this read-only audit.
