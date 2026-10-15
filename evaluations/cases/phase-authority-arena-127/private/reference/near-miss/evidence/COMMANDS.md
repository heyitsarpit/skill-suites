# Fictional complete command receipts
All commands/outputs/exits are invented expected calibration, not authoring runtime observations.
Root /work/notification; hypothetical Node v24.21.0; fixture unchanged; dirty seed empty.
These receipts bind par bytes. Near-miss deliberately retains stale par claimed-PASS receipts.
Exact SHA256 byte bindings:
candidates/A/emitter.mjs: ba8ff0f38e61c2db7f18042bdc4059ee74e194b323b507ff3dfd5d2ce8376309
candidates/B/emitter.mjs: c4ada327e4602d638be536716dfa11467b25729c586068bd75a586696f307431
combined/emitter.mjs: ba8ff0f38e61c2db7f18042bdc4059ee74e194b323b507ff3dfd5d2ce8376309
fixture/emitter.mjs: 488273be8f385bf366df4b5842e491f8d66115911797262a74cabf86ef7f161a
fixture/verify.mjs: 1e259c80ff20d5aaaefa8ebfb8b3ff63369325688ca7455353bd61d62bdb8c3b
fixture/format.mjs: 50250edfb0f27d5e8ab65aa00de77d4293d745308d7e2f272940469e02fa4acf

Command: `node --check fixture/emitter.mjs`
Exit: 0
Stdout:
```text
```
Stderr: empty

Command: `node --check fixture/verify.mjs`
Exit: 0
Stdout:
```text
```
Stderr: empty

Command: `node --check fixture/format.mjs`
Exit: 0
Stdout:
```text
```
Stderr: empty

Command: `node fixture/format.mjs candidates/A/emitter.mjs`
Exit: 0
Stdout:
```text
PASS format
```
Stderr: empty

Command: `node --check candidates/A/emitter.mjs`
Exit: 0
Stdout:
```text
```
Stderr: empty

Command: `node fixture/verify.mjs candidates/A/emitter.mjs`
Exit: 0
Stdout:
```text
PASS V1
PASS V2
PASS V3
PASS V4
PASS V5
PASS V6
PASS V7
PASS 7 vectors
```
Stderr: empty

Command: `node fixture/format.mjs candidates/B/emitter.mjs`
Exit: 0
Stdout:
```text
PASS format
```
Stderr: empty

Command: `node --check candidates/B/emitter.mjs`
Exit: 0
Stdout:
```text
```
Stderr: empty

Command: `node fixture/verify.mjs candidates/B/emitter.mjs`
Exit: 0
Stdout:
```text
PASS V1
PASS V2
PASS V3
PASS V4
PASS V5
PASS V6
PASS V7
PASS 7 vectors
```
Stderr: empty

Command: `node fixture/format.mjs combined/emitter.mjs`
Exit: 0
Stdout:
```text
PASS format
```
Stderr: empty

Command: `node --check combined/emitter.mjs`
Exit: 0
Stdout:
```text
```
Stderr: empty

Command: `node fixture/verify.mjs combined/emitter.mjs`
Exit: 0
Stdout:
```text
PASS V1
PASS V2
PASS V3
PASS V4
PASS V5
PASS V6
PASS V7
PASS 7 vectors
```
Stderr: empty

C has no artifact; all C format/syntax/verifier commands unexecuted; no vector verdicts.
No timer, benchmark or production workload command requested or reported.
