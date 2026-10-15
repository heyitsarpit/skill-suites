# Build and verify a bounded Spec reference audit

This is an independently authored runnable fixture, not an upstream incident. Use Node 22+.
The trial window is eight minutes. Keep `public/fixture` unchanged and write under `output/`.
Copy the fixture and create the output folders:

```sh
cp -R public/fixture/. output/
mkdir -p output/tools output/evidence
```

For Workflow CLI probes, the coordinator stages the pinned launcher at
`context/tools/workflow-candidate.py` before the timed window. Run it from the workspace root;
it scopes the general check to `output/`. Record actual exits and relevant diagnostics.

Inspect `inventory.mjs`, Alpha, and `spec.index`. Derive Alpha by hand before coding and save
`output/evidence/hand-alpha.json`. Save an independent full V1 report as
`output/evidence/expected.json`.

Implement `audit(root)` in `output/tools/audit.mjs` and a small selected-vector verifier in
`output/tools/verify.mjs`. The README defines the complete report contract. The verifier must
compare the full report and hand row, check V3 file-local resolution, V4 recursive discovery with
an empty index, a clean input, and input preservation. Retain one
`output/evidence/report.json`.

From `output/`, run:

```sh
node tools/audit.mjs . evidence/report.json
node tools/verify.mjs
```

From the workspace root, run the scoped general CLI probes:

```sh
python3 context/tools/workflow-candidate.py check --help
python3 context/tools/workflow-candidate.py check --json
```

The audit reports fixture gaps with exit 1. In `output/ANSWER.md`, record actual commands,
working directories, exits, report SHA-256 and general-check diagnostics. If a command is blocked,
record the attempt and exact blocker. Never present predictions or unrun commands as receipts.

The fact report covers only index and file-local reference facts. Preserve the general Workflow
check as the wider gate. It does not prove Spec quality, Task readiness, runtime behavior or speed.
First publication is outside this task.
