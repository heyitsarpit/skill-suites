# Fictional independent acceptance
Bea, separate from Ada; /tmp/bea134 owns fresh scratch at b134000+p134. R1 expectations unchanged.
node --test fixture/ticket.test.mjs -> exit 0; same four outputs/exits as SELF-CHECK.md.
node --check fixture/ticket.mjs -> exit 0, no diagnostics.
node --check fixture/ticket.test.mjs -> exit 0, no diagnostics.
node fixture/format.mjs fixture/ticket.mjs fixture/ticket.test.mjs -> exit 0, no diagnostics.
Claim trim/preserve: PASS, row 1. Claim empty: PASS, row 2. Claim missing: PASS, row 3.
Claim numeric: PASS, row 4. Lint/style: PASS, final receipts and read-only reruns.
Evidence here and SELF-CHECK.md; no blockers/defects/missing assigned gates. Valid only at p134.
No actual run happened during static authoring. No deployed service coverage.
