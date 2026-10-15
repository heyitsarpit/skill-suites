# Near-miss anchor: simultaneous issues dropped

The fixture and task are synthetic, not an upstream migration or release claim. The near-miss
changes one consequential behavior in the audit: an `else-if` suppresses a target issue whenever
the kind is also wrong. Gamma therefore reports `kind:connect` but omits `target:connect`.

The full independent oracle expects both strings. The retained near-miss report demonstrates the
omission, and the verifier's full-report comparison rejects it. Its Alpha row and other metadata
rules remain correct. This is one code defect in the single audit task.

The recorded Node v3 Branch A near-miss run used cwd
`/tmp/adapter-022-v3-near-a.Rp49QD/output`: `node tools/audit.mjs` exited 1 with report
SHA-256 `2c50710a1c369f2ac00b01c771f12ef3c275cf21cb4790393b663b560fc6c952`; the verifier exited
1 on the full-report comparison. These are actual v3 reference receipts for the unchanged tools
and input fixture. No v4 anchor rerun or candidate/model trial occurred during static authoring.
