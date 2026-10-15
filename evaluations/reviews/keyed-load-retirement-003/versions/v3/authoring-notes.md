# V3 authoring note

Scope: case `keyed-load-retirement-003` only. V1 and v2 remain frozen and unchanged.
V3 removes architecture prescriptions from the public request and scores observable
sharing, result identity, completion, retirement, and independent key progress.
The near-miss intentionally reuses a completed result while earlier callers drain.

Changed from v2 (path and final SHA-256):
- `case.json`
  `888067764eb64b47a43f0c579a772270bb6073399f5e93f1658d007f5bd2baab`
- `private/calibration.md`
  `875d8e624020f1f565e42a7aee97265de883c5af9b71368f39fe7291fcd42e43`
- `private/provenance.md`
  `57c6a013065e4b92eee4742c508ededda20d3d913b52ed05b1b6b162deff0f89`
- `private/reference/near-miss/REQUEST.md`
  `f20ff50beb0df6ce0f808f2e745b96445c6661e2c72365796f262519e1073afa`
- `private/reference/near-miss/internal/metadata/KeyedLoads.spec.txt`
  `9db98efbb75d55f5ce53213e1600c4a71de759ee58645bc6c558fd23d13cbae4`
- `private/reference/par/REQUEST.md`
  `f20ff50beb0df6ce0f808f2e745b96445c6661e2c72365796f262519e1073afa`
- `private/reference/par/internal/metadata/KeyedLoads.spec.txt`
  `107d5ee61fb3313efe513c79a5d113d6598879d3956ab95ec6b4e04a2ff2dec5`
- `private/rubric.md`
  `f274cd3f9ff6ce22fa1e99de3de345f7e073e4fe07467b476ff40243eab922b3`
- `private/verification-vectors.md`
  `7987d4e2c6d9e2daaa56542c03f01ca32c8116ef2878a67afd0be579650cfb08`
- `public/request.md`
  `f20ff50beb0df6ce0f808f2e745b96445c6661e2c72365796f262519e1073afa`

V3 packet SHA-256: `4e58f91f1886c8c21395340a1541b31cc99e7296b45e0606a2426bc6c187e481`.
V2 frozen packet SHA-256: `b44870c711a82c55c6723b571c962b1a296cb9ceddafaa0dae580ebe61957c4d`.

Checks passed: v1 and v2 frozen packet guards; v3 packet guard; par and near-miss
`workflow index`, `workflow check`, and `workflow format --check` in separate temporary
roots; identical public request bytes in both anchors; Markdown lines at most 100 characters.
No candidate runs, trials, skill edits, or commits were performed.

This snapshot records identity only. Independent review and a separate freeze remain pending.
