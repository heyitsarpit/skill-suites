# V5 source and adaptation provenance

The source cross-section is static local Workflow guidance and `spec-lang` discovery, grammar and
help text. It provides context for a narrow audit of index entries and file-local `open_by`
references. The synthetic format, issue schema, fixture defects and audit code are independently
authored; no upstream incident or general Spec validation is claimed.

The case metadata pins exact method, source and launcher file hashes. The pinned scoped launcher
is the external source named in `case.json` under `source_bindings`. Its SHA-256 is
`48bbeb2d6f081a56522e4f9274336a4c21e3bc78bdce52c45e66f69e2ebd2d7d`. Before any candidate
window, the coordinator must stage this exact file at `context/tools/workflow-candidate.py` through
the runner's `--shared-dir` handoff. Do not copy the preflight canary helper.

The `spec-lang` package declares `UNLICENSED`; no implementation or license grant is redistributed.
Source snippets are not copied into the public fixture. Method bindings do not confer a license.

The stored par audit and prior selected-vector verifier were executed on the synthetic fixture with
Node v24.21.0. The scoped wrapper previously ran `check --help` and `check --json` from a temporary
workspace root. These are v3 Branch A reference receipts, not v5 reruns or candidate/model trials.
They establish only fixture and wrapper behavior, not general Workflow or Spec quality.

V5 review repair: both calibrated audits now preserve the public issue order instead of sorting
issue IDs. Both verifiers include a supplemental combined-defect row with reverse-lexical
Q3/Q2 refs to check index issue precedence and first-occurrence reference order. The cross-file
near miss remains distinct only in global-versus-file-local resolution behavior. The old
authoring-guidance hash is labeled historical and non-runtime; it is not staged for candidates.
