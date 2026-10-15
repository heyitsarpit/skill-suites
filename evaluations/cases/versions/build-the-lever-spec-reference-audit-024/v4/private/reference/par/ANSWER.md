# Reference par: bounded fact audit

This independently authored fixture is not an upstream incident. The audit covers only the public
index and file-local reference facts. It does not prove general Spec quality or replace the wider
Workflow check.

Alpha has two index entries, root ID `Alpha`, local reference `Q1`, and `index-duplicate`. The full
report also records Beta's unresolved local `Q2`, omitted Gamma, and index-only Ghost. The audit
reuses `readIndex`; one report and the selected-vector verifier exercise the bounded contract.

Carried v3 Branch A reference receipts, Node v24.21.0, cwd
`/tmp/workflow-024-v3-par.mOltAo/output` unless stated:

- From workspace root `/tmp/workflow-024-v3-par.mOltAo`,
  `python3 context/tools/workflow-candidate.py check --help` exited 0.
- `node tools/audit.mjs . evidence/report.json` exited 1 for fixture defects. The retained report
  SHA-256 is `8eb4bc8dec987fbf8b593b53ac8f2f67b9ebca7dfd0f8d9c605d1d2dca7ac75a`.
- `node tools/verify.mjs` exited 0. The v3 verifier checked hand/full parity, V3/V4/V5, a clean
  input, rerun bytes, absent-root exit 2 and unchanged input digest
  `086fcedeceec4586b54983892a0616667ac56a01ddaec69d23997417ffdb5a9a`.
- From the workspace root, `python3 context/tools/workflow-candidate.py check --json` exited 1
  with `SPEC_INDEX_STALE` and two Beta `UNRESOLVED_REFERENCE` diagnostics.

These observed runs used the v3 fixture, which included two unrelated manual documents removed from
the v4 packet. The audit reads only the Spec inputs, but the old whole-fixture digest does not bind
the new v4 fixture. The v4 packet was authored statically: no v4 verifier or wrapper rerun,
candidate trial or model trial occurred. Do not present the historical digest as a v4
input-preservation receipt.

The scoped launcher is staged by the coordinator at `context/tools/workflow-candidate.py` through
`--shared-dir`. Keep `workflow check` as the wider gate and use the fact report as additional
evidence. No index rebuild, publication, speed claim or upstream behavior is inferred.
