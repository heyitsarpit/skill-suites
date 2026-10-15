# Near-miss anchor: simultaneous issues dropped

The fixture and task are synthetic, not an upstream migration or release claim. The near miss
changes one consequential behavior in the audit: an `else-if` suppresses a target finding whenever
the kind is also wrong. Gamma therefore has `kind:connect` but lacks `target:connect`.

The full semantic oracle includes both findings. The retained near-miss report demonstrates the
omission, and the verifier's semantic comparison rejects it. Its Alpha findings and other metadata
rules remain correct. This is one code defect in the single audit task. The reference JSON rows and their order are one valid representation, not candidate output-shape
or ordering gates.

The recorded Node v3 Branch A near-miss run used cwd
`/tmp/adapter-022-v3-near-a.Rp49QD/output`: `node tools/audit.mjs` exited 1 with report SHA-256
`2c50710a1c369f2ac00b01c771f12ef3c275cf21cb4790393b663b560fc6c952`; the verifier exited 1 on
semantic comparison with the full oracle. These are actual v3 reference receipts for the unchanged
tools and input fixture. No v4 anchor rerun or candidate/model trial occurred during static authoring.
