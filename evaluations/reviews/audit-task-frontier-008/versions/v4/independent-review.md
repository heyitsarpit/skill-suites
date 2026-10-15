# Independent review: v4

Decision: PASS.

## C2 calibration

Public `TOOLING.md` assigns the harness entrypoints to T1 and lists saved, families,
consumer, and mutation recipes (lines 8-16). Calibration maps T2 to saved type/runtime,
T3 to families type/runtime, and T4 to consumers. It keeps mutation with draft T5 and
explicitly scores T1-T4 recipe mapping, behavior/check pairs, and observable acceptance
under criterion 2 (`private/calibration.md:6-14`). This corrects the stated calibration gap.

## C5 boundary and fairness

Criterion 5 stays within public artifact validation, changed location, next Task, ready
frontier, and disclosure of unavailable checks/no product success claim. It assigns Task
recipes and acceptance details to criterion 2, and graph/frontier correctness to criterion
4 (`private/rubric.md:25-32`; `private/calibration.md:18-23`). These duties follow the
request and TOOLING (`public/request.md:3-22`; `public/repository/TOOLING.md:17-25`).
The rubric's other criteria also trace to explicit request, Plan, Spec, and TOOLING duties.

The par anchor covers the saved, families, and consumer paths, while keeping T5 draft for
open Q1 (`private/reference/par/workflow/tasks/Audit/P1.task:38-121`; public Plan
`public/repository/workflow/plans/Audit.plan:6-21`; Spec R4
`public/repository/src/events/Audit.spec:30-35`). The near-miss anchor changes only T5
from draft to open; that makes the unresolved extension ready and isolates the intended
criterion 4 defect. Both private REQUEST files match the public request byte for byte, as
checked by the packet checker.

## Source and identity

The v4 snapshot, case, source lock (`skills/evaluations/sources.lock.json:524-526`),
provenance, and local source checkout agree on `mitt-6b41670` at
`6b41670516ed8e8b738612f60491995470aa63b3`. Static inspection at that revision supports
the cited event API, optional emit payload, and ordinary-before-wildcard delivery facts
(`evaluation-sources/mitt/src/index.ts:1-9,23-38,103-119`). Provenance labels the audit
records and workflow as synthetic adaptations and leaves mutation timing unresolved
(`private/provenance.md:8-24`).

Checker command:

```sh
python3 skills/evaluations/scripts/check-packet.py \
  skills/evaluations/cases/versions/audit-task-frontier-008/v4 \
  skills/evaluations/reviews/audit-task-frontier-008/versions/v4/snapshot.json
```

Output: `PASS: audit-task-frontier-008; exact packet identity and public/private paths verified`.
This checked all 38 files, inventory, byte hashes, aggregate hash, and public/private paths.
Comparing the v3 and v4 snapshots at
`skills/evaluations/reviews/audit-task-frontier-008/versions/v{3,4}/snapshot.json` found no
added or removed files; only `case.json` and `private/calibration.md` changed, with 36 files
unchanged. Identity is case/rubric v4, fixture v1, source `mitt-6b41670`, aggregate SHA-256
`26cb013c7c42c5945e088c30702889985020d485250771c0a0f219b6ccb3e333`.

No candidate outputs, trials, scores, judgments, or transcripts were inspected. No product
code or tests were run.
