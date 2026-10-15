# Independent review: audit-task-frontier-008 v2

**Decision: HOLD**

**Packet SHA-256:** `9d5de8c141da245176d19e7b33de4de3d66c912502105315ea3b1ed42c5af0b3`

**Scope.** Read the complete 38-file v2 packet, snapshot, handoff, canonical v1 packet,
and both private reference anchors. No candidate output, trial, judgment, transcript,
or run directory was read. No packet edits, product execution, or trials were made.

## Findings

- **C2: PASS.** `private/rubric.md:13-17` limits criterion 2 to public behavior/check
  pairing, observability, and complete-slice coverage. It explicitly excludes named write
  scopes and task-local self-check/handoff actions with separate acceptance. This aligns
  with `public/request.md:14-15`; C2 no longer adds those hidden gates.
- **C5: HOLD.** `public/request.md:3-4` asks the short handoff to name locations, next Task,
  and independent ready frontier. Lines 17-22 require recipe resolution, unavailable
  prerequisites, and artifact validation. `public/repository/TOOLING.md:17-19` places
  exact commands, observations, and evidence paths in future behavior evidence. However,
  `private/rubric.md:25-27` says the concise final handoff meets par “through exact fixture
  check recipes, expected observations, evidence paths” as well as the frontier. Both
  private `ANSWER.md` files omit those details; the par Task artifact carries the task-level
  recipes, acceptance observations, and evidence paths. Read literally, C5 can penalize a
  compliant concise handoff for not repeating details the public task does not request there.
  Clarify that C5 grades the final handoff on the public fields and truthful prerequisite
  status, while recipe/observation/evidence detail is judged in the Task artifact.

## Grounding and anchors

- Public request bytes match both private `REQUEST.md` files; the packet checker confirms it.
- Par and near-miss have identical inventories and differ only at
  `workflow/tasks/Audit/P1.task`: near-miss changes T5 from `draft` to `open`. Both
  `ANSWER.md` files are identical. Artifact queries confirm par ready is T1/T99, near-miss
  adds T5, `next` is T1 in both, and T5 is respectively `task-not-open` and ready.
- Provenance identifies a pinned MIT source and marks the fixture prose/records synthetic;
  the packet makes no claim that product behavior or tests were executed.

## Identity and checks

- V2 inventory: 38 files; snapshot inventory and every byte count/hash match. Computed
  aggregate equals the snapshot SHA above.
- V1-to-v2 byte comparison: no added or removed files; exactly `case.json`,
  `private/calibration.md`, and `private/rubric.md` changed.
- `check-packet.py CASE SNAPSHOT`: **PASS**, exact identity and public/private paths verified.
- Workflow `check --root` on public, par, and near-miss: **Repository is valid** for all.
- On both anchors, ran ready, next, and T5 `show --why` queries; results match calibration.

## Commands

```sh
python3 skills/evaluations/scripts/check-packet.py \
  skills/evaluations/cases/versions/audit-task-frontier-008/v2 \
  skills/evaluations/reviews/audit-task-frontier-008/versions/v2/snapshot.json
node /Users/arpit/Developer/workflow/spec-lang/dist/workflow-cli-bootstrap.js \
  check --root skills/evaluations/cases/versions/audit-task-frontier-008/v2/public/repository
```

The same workflow `check` and readiness queries were run with each private anchor as
`--root`. No trial or product test was run.
