# Author handoff — build-the-lever-spec-reference-audit-024 v5

Packet: `skills/evaluations/cases/versions/build-the-lever-spec-reference-audit-024/v5`
Snapshot: `skills/evaluations/reviews/build-the-lever-spec-reference-audit-024/versions/v5/snapshot.json`
Case SHA-256: `09b36a9e189d2b630c838c2d0bf429b668c8a5bf2aab4454cbf1596ee3d15b4d`

V5 resolves both v4 blockers: the public README now declares report fields and row ordering,
and the timed selected verifier scope matches the request, rubric, calibration, and par verifier.
Additional V5/V6, rerun-byte and absent-root vectors remain optional diagnostics outside the timed
score. The exact pinned launcher is staged under the neutral shared context and preflighted against
a temporary fixture root. `check --help` exited 0; `check --json` exited 1 with the expected stale
index and two Beta unresolved-reference diagnostics. Exact receipt is `pretrial-tool-preflight.json`.

Static packet guard passed. No candidate trial or skill edit occurred during authoring. Please
independently check packet identity, public/private boundary, report-contract entailment, rubric and
anchor calibration, source/method pins, selected duty feasibility, and the staged launcher.
