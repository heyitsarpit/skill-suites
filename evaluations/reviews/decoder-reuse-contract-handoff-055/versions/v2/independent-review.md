Verdict: **BLOCKED. Do not freeze case 055 v2 yet.** No v2 snapshot or freeze was created.

Identity: `decoder-reuse-contract-handoff-055`, version 2, at
`skills/evaluations/cases/versions/decoder-reuse-contract-handoff-055/v2`.
The case JSON, public request, Plan, and P1 Task hashes match the authoring handoff.

1. **Recalibrate the private anchors against v2.** All 20 files in the v2 par and near-miss
   reference trees are byte-identical to v1. Both private `REQUEST.md` copies still contain the
   v1 instruction to use T1 for the contract, make both caller Tasks depend on T1, and leave no
   edge between callers. They differ from the v2 public request, which asks the method to derive
   boundaries and ordering (`public/request.md:7-10`). The copied Tasks cite
   `@plan.Decode.C2`; v2 C2 now limits edits to `P1.task` (`public/.../Decode.plan:16-18`), while
   the rubric and calibration still assert the v1 graph (`private/rubric.md:11-15`,
   `private/calibration.md:7-14`). O2/O3 and the separate file/network test recipes may support
   that graph, but the unchanged references do not establish it from v2 evidence. The fixture
   omits product caller source/test files, so their asserted disjoint paths and resources are not
   independently visible.

   Recopy v2 `public/request.md` into both private request anchors. Re-author or revalidate both
   answers from the v2 Plan, remove or replace C2 as dependency rationale, and recalibrate the
   no-edge near miss. Either expose evidence for independent caller paths/resources or let the
   rubric accept other graphs justified by the available facts.

2. **Fix packet inventory before rerunning the guard.** `case.json` lists 9 public and 27 private
   files, but `AUTHORING-HANDOFF.md` is an extra file inside the packet directory. The required
   `check-packet.py` run exited 1 at its exact-inventory assertion. Move the handoff outside the
   case input directory, regenerate an external snapshot, and rerun the validator. The validator
   will also compare each private reference request byte-for-byte with the v2 public request;
   both current copies fail that comparison.

The block Decode contract and stream distinction are grounded in the pinned Snappy source, and
the source and license hashes match. Plan outcomes, preservation constraints, P1-only recording
scope, and future-only product checks are coherent. Artifact observations remain separate from
product claims. The to-task method pin matches; the method pin for
`skills/evaluations/docs/authoring.md` is stale (expected `5232d21b…`, current `c60c9ea9…`).
Confirm whether that pin intentionally refers to historical authoring guidance and resolve it
before freeze.
