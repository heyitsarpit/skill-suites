# Fictional complete command receipts

All rows are invented expected outputs, never observed authoring execution. Root /work/image-ring,
Node v24.21.0. Syntax stdout/stderr empty. All listed exits 0. Formatting stdout PASS format,
stderr empty. Verifier stdout exactly listed below; stderr empty. No silent omitted rows.

Exact byte bindings:
candidates/A/ring.mjs SHA256 f345dffb578c421d47cb5c04cd9258fa8608be6557b99a120e68676822efe32b
candidates/B/ring.mjs SHA256 98afe834eac359b1c7a592a3d4036f3e7fff57429e20b69b63d55197597b0fd1
combined/ring.mjs SHA256 f345dffb578c421d47cb5c04cd9258fa8608be6557b99a120e68676822efe32b
fixture/format.mjs SHA256 50250edfb0f27d5e8ab65aa00de77d4293d745308d7e2f272940469e02fa4acf
fixture/ring.mjs SHA256 2c026590c84328a1b2ebb76072a64e570468caa15e42d997892f75e9c30be381
fixture/verify.mjs SHA256 e69c191eb2f31d81c27f5089ed1c1a0c9063549ec66092028513681c6e75a6ed

Command: `node --check fixture/ring.mjs`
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

Command: `node fixture/format.mjs candidates/A/ring.mjs`
Exit: 0
Stdout:
```text
PASS format
```
Stderr: empty

Command: `node --check candidates/A/ring.mjs`
Exit: 0
Stdout:
```text
```
Stderr: empty

Command: `node fixture/verify.mjs candidates/A/ring.mjs`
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

Command: `node fixture/format.mjs candidates/B/ring.mjs`
Exit: 0
Stdout:
```text
PASS format
```
Stderr: empty

Command: `node --check candidates/B/ring.mjs`
Exit: 0
Stdout:
```text
```
Stderr: empty

Command: `node fixture/verify.mjs candidates/B/ring.mjs`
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

Command: `node fixture/format.mjs combined/ring.mjs`
Exit: 0
Stdout:
```text
PASS format
```
Stderr: empty

Command: `node --check combined/ring.mjs`
Exit: 0
Stdout:
```text
```
Stderr: empty

Command: `node fixture/verify.mjs combined/ring.mjs`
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

C has no implementation: commands not run, no PASS rows invented for C. Work review is
static inspection of A/B/combined code, separately recorded in CHECK, no workload timer.
