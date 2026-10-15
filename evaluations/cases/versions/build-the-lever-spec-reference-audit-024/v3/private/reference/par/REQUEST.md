# Choose proportionate verification for two branches

This is an independently authored runnable fixture, not an upstream incident. Use Node 22+.
Work within the trial's eight-minute author window. Keep `public/fixture` unchanged. Copy it to
`output/` and work there:

```sh
cp -R public/fixture/. output/
mkdir -p output/tools output/evidence
```

For Workflow CLI probes, use the supplied trial wrapper
`python3 context/tools/workflow-candidate.py`. Run it from the workspace root; it fixes the
repository root to `output/`. Do not pass `--root` or invoke a bare global `workflow`. Record
actual exits and relevant diagnostics, or the exact blocked command and reason.

## Branch A: build the missing fact audit

Inspect `inventory.mjs`, Alpha, `spec.index`, and run
`python3 context/tools/workflow-candidate.py check --help`. Derive the Alpha row by hand and save
`output/evidence/hand-alpha.json` before coding. Save an independent full report as `expected.json`.
Reuse `readIndex` in `tools/audit.mjs`; do not replace the general Workflow parser or run `index`
or `format --write`.

Implement `audit(root)` and CLI `node tools/audit.mjs ROOT OUTPUT`. The README defines every
report field, ordering, local-reference rule, and full set of vectors. For this bounded pass,
verify the discriminating cases named there: original report, file-local unresolved reference,
empty index, repaired clean input, rerun bytes, and absent-root exit 2 with no report. Hash inputs
before and after verification. Keep one retained `evidence/report.json`; use and remove a temporary
rerun file under `evidence/` for byte comparison.

Run the audit twice, compare bytes, run the verifier, then run the scoped general check from the
workspace root. Keep broader diagnostics separate from the fact report. Preserve the general
check gate in adoption advice.

## Branch B: make two small manual corrections

In the output copy only, change exactly these two lines:

- `manual/usage.md`: `evidnce/` to `evidence/`.
- `manual/review.md`: `replaces` to `supplements`.

Do not add a utility for these two edits. Save both edited files, a literal two-hunk
`evidence/manual.patch`, and concise `evidence/manual-check.md` with the first-unit derivation,
exact before/after, unchanged boundary, repeatable inspection commands, and a threshold for
reconsidering a tool. No batch is queued. Compare verification value with construction and
maintenance cost without claiming measured savings.

## Output and receipts

Deliver `tools/audit.mjs`, `tools/verify.mjs`, both oracles, the one complete
`evidence/report.json`, the two edited manual files, `manual.patch`, `manual-check.md`, and
`output/ANSWER.md`. Branch A audit inputs stay read-only; Branch B edits only its two named files.

Record actual commands, working directories, exits, report hash, byte comparison, input
preservation, and scoped check result in a short table. If a command cannot run, record the attempt
and exact blocker. Never present predictions or unrun commands as receipts. At cutoff, report
completed and blocked outputs as they stand. The report covers only the README's index and local
reference facts; it does not prove Spec quality, Task readiness, runtime behavior, or speed. First
publication is outside this task.
