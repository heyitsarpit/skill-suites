# Authoring handoff: adapter first-publish task boundary v2

Status: authored; independent review pending; not frozen or trial-ready.
Case: `evaluations/cases/versions/adapter-first-publish-task-boundary-056/v2`.
Aggregate SHA-256: `158fe1de652f7de3b19e82eb483ed3cd581f8199d86ce3f2690352f88b67075a`.

## Repair

V1 public Request and Plan named T1/T2, prescribed their dependency, and ruled out T99 as a
blocker. V2 replaces these with release outcomes, source facts, authority boundaries, and product
execution limits. The public contract preserves existing IDs but leaves task count, decomposition,
and graph edges open.
The source guide retains the documented commands and release behavior.

The public fixture is a real pre-solution state. Par and near-miss both preserve its non-Task
artifacts; their Task graph differs only in the near-miss T99 blocker. Both private Request copies
match the v2 public request. Private anchor links now cite the v2 Plan meanings.
The rubric requires existing IDs to remain stable and accepts different task decompositions and
edge layouts while requiring source-grounded release steps and an independent core release.

## Checks

- Packet inventory and bytes: `check-packet.py` PASS; 39 files, 44,281 bytes.
- Workflow CLI: all 21 checks pass across public, par, and near-miss roots.
- CLI receipt: `evaluations/reviews/adapter-first-publish-task-boundary-056/versions/v2/`
  `artifact-checks.json`.
- Pinned Hono guide/license and substantive candidate-method hashes match. The auxiliary
  evaluation-authoring guard hash is stale and is not a candidate input.
- Public request, Plan, rubric, and both private Request copies have no lines over 100 columns.
- No product build, test, release, publication, npm setup, or candidate trial was run.

The first CLI attempt used a stale sibling checkout path and executed no fixture command. I
corrected the launcher path to the current `workflow/spec-lang` checkout before recording them.

Review only this v2 packet and its pinned source. Read both private anchors, rubric, calibration,
provenance, and artifact receipt. Check that the repaired prompt preserves source obligations
without supplying a task graph solution. Confirm the stable-ID contract matches `to-task` while
leaving decomposition open. Do not substitute v1 scoring for anchor calibration; freeze only if all
review gates pass.
