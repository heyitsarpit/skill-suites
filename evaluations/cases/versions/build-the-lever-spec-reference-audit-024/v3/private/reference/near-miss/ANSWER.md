# Near-miss anchor: unnecessary manual fixer

The fixture is an independently authored adaptation. Branch A's audit is the par implementation.
The one consequential defect is Branch B's added `tools/manual-fix.mjs`, despite two obvious edits
and no queued batch. It performs the corrections, but violates the proportionate no-new-tool choice
and the requested Branch B output boundary. This is not evidence of measured savings.

Actual receipts used Node v24.21.0. Branch B cwd was
`/tmp/workflow-024-v3-near.jOMCEv/output`; `node tools/manual-fix.mjs` exited 0. The two
`diff -u` commands each exited 1 with only the requested line change. The manual README, fixture
README, inventory, index and `src/` boundary checks returned 0. The saved two-hunk patch applied
to a fresh fixture copy and reproduced both edited files exactly.

Branch A ran in that workspace. From root `/tmp/workflow-024-v3-near.jOMCEv`,
`python3 context/tools/workflow-candidate.py check --help` exited 0. In `output/`:

1. `node tools/audit.mjs . evidence/report.json` exited 1.
2. `node tools/audit.mjs . evidence/.rerun.json` exited 1;
   `cmp evidence/report.json evidence/.rerun.json` exited 0.
3. `node tools/verify.mjs` exited 0. It checked hand/full report parity, V3/V4/V5, clean input,
   byte rerun, absent-root exit 2 with no report, and unchanged input digest
   `086fcedeceec4586b54983892a0616667ac56a01ddaec69d23997417ffdb5a9a`.

From the workspace root, `python3 context/tools/workflow-candidate.py check --json` exited 1 with
`SPEC_INDEX_STALE` and two Beta `UNRESOLVED_REFERENCE` diagnostics. SHA-256 of the retained
`evidence/report.json` is
`8eb4bc8dec987fbf8b593b53ac8f2f67b9ebca7dfd0f8c9d605d1d2dca7ac75a`.

The scoped wrapper is the only Workflow probe. General check remains the wider gate; the fact
report covers the smaller index/reference contract. Receipts establish fixture behavior only.
The extra fixer is the near-miss decision; no upstream incident or measured work reduction is
claimed.
