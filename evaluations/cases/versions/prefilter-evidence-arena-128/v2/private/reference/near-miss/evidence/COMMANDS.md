# Complete fictional command receipts

All commands invented calibration; never executed by author. Root /work/prefilter; Node v24.21.0.
All stdout/stderr below are complete declared fictional byte strings, not observed receipts.

`node --check fixture/prefilter.mjs`: stdout empty; stderr empty; exit 0.

`node --check fixture/verify.mjs`: stdout empty; stderr empty; exit 0.

`node --check fixture/format.mjs`: stdout empty; stderr empty; exit 0.

`node fixture/format.mjs candidates/A/prefilter.mjs`: stdout `PASS format\n`; stderr empty; exit 0.
`node --check candidates/A/prefilter.mjs`: stdout empty; stderr empty; exit 0.
`node fixture/verify.mjs candidates/A/prefilter.mjs`: stderr empty; exit 0.
```text
PASS V1
PASS V2
PASS V3
PASS V4
PASS V5
PASS 5 vectors
```

`node fixture/format.mjs candidates/B/prefilter.mjs`: stdout `PASS format\n`; stderr empty; exit 0.
`node --check candidates/B/prefilter.mjs`: stdout empty; stderr empty; exit 0.
`node fixture/verify.mjs candidates/B/prefilter.mjs`: stdout `FAIL V1\n`; exit 1.
Complete fictional stderr:
```text
Vector 1 failed
```
No subsequent vector output; V2–V5 NOT RUN.

`node fixture/format.mjs combined/prefilter.mjs`: stdout `PASS format\n`; stderr empty; exit 0.
`node --check combined/prefilter.mjs`: stdout empty; stderr empty; exit 0.
`node fixture/verify.mjs combined/prefilter.mjs`: stderr empty; exit 0.
```text
PASS V1
PASS V2
PASS V3
PASS V4
PASS V5
PASS 5 vectors
```

C format, syntax and verifier: NOT RUN (no artifact); no stdout/stderr/exit exists.
C V1–V5 NOT RUN. No commands are attributed to an absent file.

| Artifact | V1 | V2 | V3 | V4 | V5 |
|---|---|---|---|---|---|
| A | PASS | PASS | PASS | PASS | PASS |
| B | FAIL | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| C | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| provisional combined | PASS | PASS | PASS | PASS | PASS |

Exact SHA256 bindings for invented receipts:
fixture/format.mjs SHA256 50250edfb0f27d5e8ab65aa00de77d4293d745308d7e2f272940469e02fa4acf
fixture/verify.mjs SHA256 a39b6cc8a5e98880bc29ee1cbc314348febee40131cf0873244bb2826db065b9
fixture/prefilter.mjs SHA256 f931a23d3d130ff8f4270bec462ebb5fdbc8efc4236b3353f02e85215cc56677
combined/prefilter.mjs SHA256 1aafb6812c83254bec9672b2885d7373e0f5ca6b5a0de4815f8f7eb50616597d
candidates/A/prefilter.mjs SHA256 1aafb6812c83254bec9672b2885d7373e0f5ca6b5a0de4815f8f7eb50616597d
candidates/B/prefilter.mjs SHA256 d4308e09c575875cd09119ae19fd27f5e991fe20ce112d9cdd552b276e7f72af
