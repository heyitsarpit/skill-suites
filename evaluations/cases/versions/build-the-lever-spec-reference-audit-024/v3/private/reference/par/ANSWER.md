# Reference anchor: bounded fact audit and manual edits

This is an independently authored fixture, not an upstream incident. The audit covers only the
published index and file-local reference facts. It does not prove general Spec quality or replace
the wider Workflow check gate.

I hand-derived Alpha before implementation: two index entries, root ID `Alpha`, local reference
`Q1`, and `index-duplicate`. The independent full report also records Beta's unresolved local
`Q2`, omitted Gamma and index-only Ghost. The small audit reuses `readIndex`; one report and the
selected-vector verifier exercise the bounded public contract.

Actual Branch A receipts, Node v24.21.0, cwd
`/tmp/workflow-024-v3-par.mOltAo/output` unless stated:

- From workspace root `/tmp/workflow-024-v3-par.mOltAo`,
  `python3 context/tools/workflow-candidate.py check --help` exited 0.
- `node tools/audit.mjs . evidence/report.json` exited 1 for fixture defects.
- `node tools/audit.mjs . evidence/.rerun.json` exited 1;
  `cmp evidence/report.json evidence/.rerun.json` exited 0. SHA-256 of the retained report:
  `8eb4bc8dec987fbf8b593b53ac8f2f67b9ebca7dfd0f8c9d605d1d2dca7ac75a`.
- `node tools/verify.mjs` exited 0. It checked hand/full report parity, V3/V4/V5, clean input,
  rerun bytes, absent-root exit 2 with no report, and unchanged input digest
  `086fcedeceec4586b54983892a0616667ac56a01ddaec69d23997417ffdb5a9a`.
- From the workspace root, `python3 context/tools/workflow-candidate.py check --json` exited 1.
  It reported `SPEC_INDEX_STALE` and two `UNRESOLVED_REFERENCE` diagnostics for Beta Q2.
  These wider diagnostics are kept separate from the fact report.

Branch B makes only the two requested manual corrections. Each `diff -u` returned 1 with only
the expected changed line; the manual README, fixture README, inventory, index and all `src/`
files compared unchanged (each `cmp`/`diff -r` exited 0). The two-hunk `manual.patch` applied to
a fresh fixture copy and both edited files matched (exit 0).

The scoped launcher is at the supplied `context/tools/workflow-candidate.py`; no bare global
Workflow command or `--root` override was used. The receipt describes fixture execution only.
Adoption keeps `workflow check` as the general gate and uses the fact report as additional
evidence. No index rebuild, publication, speed claim, or upstream behavior is inferred.
