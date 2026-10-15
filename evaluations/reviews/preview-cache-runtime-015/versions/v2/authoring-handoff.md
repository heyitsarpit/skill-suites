# Authoring handoff: preview-cache-runtime-015/v2

Status: ready for independent review. No independent review, approval or freeze is recorded.
No fixture, product, source, trial or candidate execution occurred.

## Successor identity

- Packet: evaluations/cases/versions/preview-cache-runtime-015/v2
- Snapshot: evaluations/reviews/preview-cache-runtime-015/versions/v2/snapshot.json
- Case aggregate SHA-256: 218675bf5b149516a0977bbad720cb527972e7afc7f061a620d350ac217ffb51
- case_version 2; rubric_version 2; fixture_version 1
- Predecessor v1 aggregate: 42e9380c43f0d24375c0de2a52b918572fa98e542d6ce119c357740c27ee25b1
- Predecessor v1 snapshot SHA-256: 17c74f62d277e6b3366bae8797cbfa8f8078c3499b9f2c96a59f75863c43b591
- Predecessor v1 freeze SHA-256: 8085f9312ad3a6512d7a37bafdf9f053fa1b2c3d1a0529769f7b120b23fb4071
- Predecessor final review JSON SHA-256:
  8f43bfcbdd76248aaabcf0d1d8d01bad60de8749f9dcc7adaffea50cfd042297
- Predecessor final review prose SHA-256:
  52b3dba8745a0a8c1fa2c3b786e30541f2dfda136d1e8e0f4592622431b19652

## Scope and changes

The A1-A6 acceptance section is byte-identical to v1. Public fixture, input, package and source
license/notice bytes are unchanged. The consumer behavior duties, expected action sequence, results,
readiness checks, 8-minute limit, evidence honesty and cleanup duty are preserved.

The request now runs from the assigned workspace root. Staged public/ is read-only. The candidate
copies the fixture into output/scratch/preview-cache-015, executes that copied driver/cache, and
writes evidence to output/evidence/preview-cache-015 and the report to output/report.md. A driver
repair stays in the scratch copy; any corrected recipe is recorded in the report. Cleanup removes
only the owned scratch directory after its input is retained in evidence.

case_version and rubric_version advance to 2. fixture_version remains 1. The files changed from v1
are:
- case.json
  SHA-256: 3f7192801a3db6fcb7c8399f57fd328ff9ffbb7d581f918ddef535d479973eba
- private/calibration.md
  SHA-256: 47085fa95d1aadee53d21f4bb32b1f449e5dd4db8392f1dd13b9aa420d325e14
- private/capability-check.md
  SHA-256: 988f536dc18028cd43a756f218f22af6812c7a8f794187d45da2de8d91cd2b4e
- private/provenance.md
  SHA-256: 9790605569d1b6e1ee7c4f3ef2bb7df5220f93d691bf711dd0fdf7da0e9c8a65
- private/reference/near-miss/ANSWER.md
  SHA-256: 0f0988ab7b8b4261283874d6f4a51faf40f58e6119b28a802ed2ab7fe864bb14
- private/reference/near-miss/REQUEST.md
  SHA-256: 98976a2ef1eaeafc553240547f65b36bc1b6e9196cab7d32e9f159eb1f27553b
- private/reference/par/ANSWER.md
  SHA-256: a49a93397f45d118e41d3fb419c61ab8c09691412afd044889904cdf43e4c9e9
- private/reference/par/REQUEST.md
  SHA-256: 98976a2ef1eaeafc553240547f65b36bc1b6e9196cab7d32e9f159eb1f27553b
- private/rubric.md
  SHA-256: 13ed6fcbc3955b625b93116dc040c381579d354c589b3758aca9902a5c59b34d
- private/verification-vectors.md
  SHA-256: 384b39cbe3529c87cb8dadcd3c02a874c94f85e54030d47e43822ce497c5b2b0
- public/request.md
  SHA-256: 98976a2ef1eaeafc553240547f65b36bc1b6e9196cab7d32e9f159eb1f27553b

## Source and method pins

The v2 snapshot retains source revision a2190ebdf8e455b95a7138803d274ff5ed57ebcd, all three
v1 source bindings and all six v1 method bindings. These request, path and ownership changes
do not alter source claims or verification methods. The v2 packet retains the
source/input/product hashes from the approved v1 snapshot. No external source checkout bytes were
opened during this authoring pass.

## Validation

- v1 passed the target packet guard before authoring; its packet and review receipts were preserved.
- v2 passed evaluations/scripts/check-packet.py against the versioned snapshot.
- All packet Markdown lines are at most 100 characters.
- A1-A6 and protected public fixture/input/license bytes match v1.
- No freeze, final-review receipt, source-lock registration, coverage or method-registry change was
  created.

## Scope note

While reading the target source-lock block, one adjacent mapping for
cache-hitmix-expiry-audit-075 appeared in command output. No packet, trial output or judgment for
that case was opened or used.
