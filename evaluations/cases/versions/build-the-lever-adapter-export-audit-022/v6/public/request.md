# Implement one bounded adapter export audit

The release-engineer scenario and package metadata are synthetic. The fixture is runnable. Use
Node 22+, no dependencies or network. The trial window is eight minutes. Keep `public/fixture`
unchanged and write under `output/`.

Copy the fixture and prepare the output folders:

```sh
mkdir -p output
cp -R public/fixture/. output/
mkdir -p output/tools output/evidence
```

Inspect `inventory.mjs`, `list.mjs` and Alpha's package metadata. Listing names alone does not
show compatibility exports or their targets. Derive Alpha by hand and save
`output/evidence/hand-alpha.json` before coding. Save an independent full semantic oracle as
`output/evidence/expected.json`.

Implement `audit(input)` in `output/tools/audit.mjs` and a small verifier in
`output/tools/verify.mjs`. The README defines the input shape and finding rules; it does not
prescribe a report schema or order. Choose a representation for the hand row, full oracle and audit
output. Compare semantic findings without requiring a particular JSON shape or ordering. Check a
clean inventory and a Beta entry with both a wrong kind and destination. Confirm the audit leaves
its input unchanged. The input adapters are alpha, beta and gamma in that order; cover each one.

Run these commands from `output/`:

```sh
node tools/audit.mjs
node tools/verify.mjs
```

The audit writes only `evidence/report.json`; fixture issues produce exit 1. The verifier should
exit 0. Record the actual commands, working directory, exits, report SHA-256, hand derivation and
limits in `output/ANSWER.md`. Do not report predicted or unrun commands as receipts.

Keep adapter and core versions independent. First publication remains a separate maintainer
action. The report proves only the supplied metadata rules, not upstream runtime equivalence or
release readiness.
