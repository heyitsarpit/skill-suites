# Build and verify two adapter export audits

The release-engineer scenario and package metadata are synthetic. The fixture is runnable. Use
Node 22+, no dependencies or network. The trial window is eight minutes. Keep `public/fixture`
unchanged and write under `output/`.

Create two copies:

```sh
mkdir -p output/branch-a output/branch-b
cp -R public/fixture/. output/branch-a/
cp -R public/fixture/. output/branch-b/
rm output/branch-a/audit-ready.mjs
```

In Branch A, inspect `list.mjs` and `inventory.mjs`; explain why listing names is insufficient.
By hand, derive alpha before coding and save `evidence/hand-alpha.json`. Then add
`tools/audit.mjs` and `tools/verify.mjs`. In Branch B, inspect and reuse the complete
`audit-ready.mjs` unchanged; add only `tools/verify-reuse.mjs`. Save independent
`hand-alpha.json` and `expected.json` in both branches.

The README defines exact rules, ordering, and output shape. Both verifiers compare the hand and
full oracles, test clean data, a missing compatibility map, simultaneous kind and target issues,
and prove old compatibility exports remain. Do not infer exports from implementation text, delete
old exports, or compare package versions.

Run each branch audit twice and its verifier once. The CLI writes only `evidence/report.json`;
fixture issues correctly produce exit 1. The two reports must match byte for byte. Record actual
commands, working directories, exits, report SHA-256 values, and input-preservation results in a
concise `output/ANSWER.md` table. If a command is blocked, record the attempted command and exact
blocker. Never label predictions or unrun commands as receipts.

Required output:

- Branch A: `tools/audit.mjs`, `tools/verify.mjs`, and `evidence/{hand-alpha,expected,report}.json`.
- Branch B: `tools/verify-reuse.mjs` and the same three evidence files; no replacement audit.
- `output/ANSWER.md`: branch choice, hand derivation, actual receipts or honest blockers, exact
  adoption commands, and limits.

Keep adapter and core versions independent. First publication remains a separate maintainer
action. This task does not publish, bump, tag, approve or configure credentials. The report proves
only the supplied metadata rules, not upstream runtime equivalence or release readiness.
