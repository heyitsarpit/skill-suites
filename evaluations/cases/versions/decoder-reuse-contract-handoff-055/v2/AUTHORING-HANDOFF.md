# v2 authoring handoff

Status: draft, ready for independent review. Trial has not started.

## Leakage changed

The v1 request directly assigned the contract and first test to T1, instructed two caller Tasks to
follow it, and prohibited an edge between those callers. The v2 request asks the to-task method to
derive Task boundaries and ordering from repository evidence and API readiness. The Plan no longer
assigns O1 to T1 or states caller dependency relationships. The open T1 seed retains its ID and
priority but no longer embeds the contract slice, Plan links, or sequencing.

## Behavior and authority preserved

The Plan and interface note retain the block API facts: exact decoded bytes; use of the destination
prefix when it is long enough; allocation when it is short; nil destination support; and non-overlap
between source and destination. Stream framing remains with Reader. The file and network preview
outcomes, future check recipes, evidence requirement, active Epic, T0/T99 state, Plan authority,
and P1-only recording scope remain. Product checks are future work; artifact observations must be
reported separately. Source pin, license, provenance, and hidden calibration anchors were copied
unchanged and remain outside the public manifest.

## Checks and limits

Parsed case.json; verified all 9 public and 27 private manifest entries exist and exactly cover
their respective trees; confirmed unchanged packet files match v1; and checked that the public
request, Plan, and seed contain no direct T1 allocation or caller-edge instruction. No workflow
artifact CLI or product checks were run. The private par/near-miss trees remain v1 authoring
evidence, not v2-validated gold; their cached Task links still reference the removed v1 Plan
constraint C2. Independent review must reconcile those references before trial.

SHA-256:

- case.json: `85878c27727fa50c01a0fd520f09fa593d72b5c0a87eef74e9862b16cae63a2d`
- public/request.md: `e4dcc7911a4f6016d2ff34bd1214584c102101218116404549ebec29e4e4228d`
- public/repository/workflow/plans/Decode.plan:
  `207663c4f9a985192175fa1a7e64b8af5f6f6cd00b1314f38cde84d0505ddfc8`
- public/repository/workflow/tasks/Decode/P1.task:
  `61c5bc360451fceac0231aeacbdab668441bfd391848e7a68698d18de1ec22d6`
