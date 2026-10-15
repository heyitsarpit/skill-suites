# v4 authoring handoff

Status: draft, ready for independent review. No candidates or trials were run.
Packet: skills/evaluations/cases/versions/audit-task-frontier-008/v4
Snapshot: skills/evaluations/reviews/audit-task-frontier-008/versions/v4/snapshot.json
Case SHA-256: 26cb013c7c42c5945e088c30702889985020d485250771c0a0f219b6ccb3e333
Versions: case 4, rubric 4, fixture 1. Source ID remains mitt-6b41670.

## Calibration correction

The v3 independent review found C2 recipe resolution was added to the rubric but not calibrated.
Calibration now maps T1 to the harness and check entrypoints, T2 to the saved type/runtime
recipes, T3 to the families type/runtime recipes, and T4 to the consumer recipe in public TOOLING.
The mutation recipe remains with draft T5 while Q1 is unresolved. C2 scores recipe mapping with
behavior/check pairs and observable acceptance. C5 still does not require repeating Task recipes,
observations or evidence paths.

## Frozen material

The public request and repository fixture, source ID and bindings, rubric, vectors, and both
complete reference anchors match v3 byte for byte. Only case.json and private/calibration.md
changed; v3 and older versions are preserved. Candidate artifacts are unchanged. The frozen v1
outputs remain designated for rejudgment under v4. No candidate was run.

## Checks and limits

- The packet checker passed for the exact v4 packet and snapshot (38 packet files).
- Recursive v3/v4 comparison found no added or removed files; only the two intended files changed.
  Public inputs, source pins, rubric, vectors, and both anchors are identical.
- Authored Markdown lines are at most 100 characters; this handoff is under 6 KB.
- No candidate outputs, scores, transcripts, judgments or trial artifacts were inspected or changed.
  No registry, coverage or installed-skill files changed; no Git staging or commit occurred.
