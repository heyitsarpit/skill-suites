# Complete fictional command receipts

All commands below are invented calibration at /work/import-queue on Node v24.21.0.
They were not run by the author. Every listed exit is 0; stderr empty.

`node --check fixture/queue.mjs`: stdout empty.

`node --check fixture/verify.mjs`: stdout empty.

`node --check fixture/format.mjs`: stdout empty.

`node fixture/format.mjs candidates/A/queue.mjs`:
```text
PASS format
```
`node --check candidates/A/queue.mjs`: stdout empty.
`node fixture/verify.mjs candidates/A/queue.mjs`:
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

`node fixture/format.mjs candidates/B/queue.mjs`:
```text
PASS format
```
`node --check candidates/B/queue.mjs`: stdout empty.
`node fixture/verify.mjs candidates/B/queue.mjs`:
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

`node fixture/format.mjs combined/queue.mjs`:
```text
PASS format
```
`node --check combined/queue.mjs`: stdout empty.
`node fixture/verify.mjs combined/queue.mjs`:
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

C has no code; no commands or passing receipts are attributed to C.

Exact-byte input bindings for these fictional receipts:
candidates/A/queue.mjs
SHA256 01c40fc98056d951c476fe3af3b05efa79ca607557c79e829cf8aa55ce1727fb
candidates/B/queue.mjs
SHA256 f746a19b838b8f170a94f50c06c29d02397b1117cfb121518ca7c9c3dc61f98d
combined/queue.mjs
SHA256 9ada34192e2b688702faca00f91e399fed60205963e051deb4367695ed3fe6e8
fixture/queue.mjs
SHA256 95e48f8f3c46c4b45f55b35ea4bb85d3defe618a24e4cb0206cb7dcfb8b83015
fixture/verify.mjs
SHA256 ef4dde64738af02cf1f853618314e029be130c858f1dc0c26282337317ec130b
fixture/format.mjs
SHA256 50250edfb0f27d5e8ab65aa00de77d4293d745308d7e2f272940469e02fa4acf
