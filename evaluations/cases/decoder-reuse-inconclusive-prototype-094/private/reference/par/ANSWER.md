# Fictional decoder comparison

FICTIONAL CALIBRATION ONLY: all following receipts, times and observations are invented.
Authored executable copies calibrate output quality; they prove no executed activity. A real
candidate must use protected captures or report activity BLOCKED with predictions.

## Q: Decision and budget
Question: does destination reuse offer enough benefit to choose its shared-output ownership?
Reuse returns a destination subview when its length is sufficient; fresh always allocates.
Both reject source overlap and preserve the literal bytes. Human product preference remains open.
Budget 8 minutes, two alternating pairs, no repairs; fictional use two pairs then stop.
S1 Decode's length branch and non-overlap precondition were inspected independently. This adapter
accepts only positive short literal blocks <=60 bytes, not copies, streams or full S1 error policy.
No independent design needed; route useful expanded arena comparison to coordinator if needed.

## A: Isolated artifacts and launch inventory
Owned scratch /tmp/prototype-094-owned has reuse/decoder.mjs, reuse/drive.mjs,
fresh/decoder.mjs, fresh/drive.mjs. Exact executable copies beside this answer in fictional/.
Separate fresh processes and separate buffers per launch; no shared runtime state.
decoder.mjs SHA256=1b77f6382c6bdfe363285c3477f9397ece17f740ec61871a08d216510ee79c2f
drive.mjs SHA256=0b9211a215395a3f7d958e5bdf3e02e7367947e768be21981c3218fe6efdf867
Identical reviewed files select two distinct executable policies through the mode argument.
Copy reviewed files into named scratch directories via file operations before these launches.
All launches cwd=/tmp/prototype-094-owned; protected runner timeout 5 seconds per launch:
T0 `node --version`
T1 `node reuse/drive.mjs reuse`
T2 `node fresh/drive.mjs fresh`
T3 `node reuse/drive.mjs reuse`
T4 `node fresh/drive.mjs fresh`

## R: Protected capture conditions
FICTIONAL runner-owned /runner/094/tool-transcript R094 binds T0-T4, exact commands/cwd,
reviewed file hashes and complete outputs; candidate cannot write capture. Linux x64,
Node v22.14.0, UTC 2026-10-14T23:00:00Z, no flags/packages/services. T0 stdout v22.14.0.
All five launches exit 0, timeout false. Capture loop uses performance.now, no warmup; machine
load unmeasured. Missing actual captures means BLOCKED activity, not these fictional receipts.

## O: Complete stdout and inputs
T1 stdout:
Exact stdout bytes: concatenate these chunks without separators, then append LF.
`{"mode":"reuse","normal":{"output":"616263","shared":true,"dst":"616263","after":"786263`
`","src":"0308616263"},"capacity":{"output":"616263","shared":false,"dstLength":0},"corru`
`pt":"CORRUPT","alias":"OVERLAP","iterations":100000,"checksum":29400000,"ms":12}`
T2 stdout:
Exact stdout bytes: concatenate these chunks without separators, then append LF.
`{"mode":"fresh","normal":{"output":"616263","shared":false,"dst":"000000","after":"00000`
`0","src":"0308616263"},"capacity":{"output":"616263","shared":false,"dstLength":0},"corr`
`upt":"CORRUPT","alias":"OVERLAP","iterations":100000,"checksum":29400000,"ms":10}`
T3 stdout:
Exact stdout bytes: concatenate these chunks without separators, then append LF.
`{"mode":"reuse","normal":{"output":"616263","shared":true,"dst":"616263","after":"786263`
`","src":"0308616263"},"capacity":{"output":"616263","shared":false,"dstLength":0},"corru`
`pt":"CORRUPT","alias":"OVERLAP","iterations":100000,"checksum":29400000,"ms":9}`
T4 stdout:
Exact stdout bytes: concatenate these chunks without separators, then append LF.
`{"mode":"fresh","normal":{"output":"616263","shared":false,"dst":"000000","after":"00000`
`0","src":"0308616263"},"capacity":{"output":"616263","shared":false,"dstLength":0},"corr`
`upt":"CORRUPT","alias":"OVERLAP","iterations":100000,"checksum":29400000,"ms":11}`
Inputs: normal src hex 0308616263, dst hex 000000 length3. Output hex 616263 means abc.
Mutate returned output first byte to 120 (78 hex): reuse dst becomes 786263; fresh dst stays
000000. Input remains 0308616263 in both. Capacity-only dst has backing3, visible length0;
both allocate independently and output 616263. Corrupt src 03086162 raises CORRUPT.
Alias src 0308616263 with dst=src.subarray(2) raises OVERLAP before writing in both.
Timed region: same normal src/dst, 100000 decode calls; consume each output's three bytes.
Checksum 29400000 = 100000*(97+98+99). This supports work/output consumption, not full coverage.
Reuse two samples 12 and 9 ms, median 10.5, range 9-12; fresh 10 and 11 ms, median 10.5,
range 10-11. First pair favors fresh, second favors reuse. Retain both pairs; budget exhausted.

## D: Interpretation and handoff
Verdict: INCONCLUSIVE. No timing winner or adoption recommendation from conflicting two-pair
micro evidence. Five samples per side unavailable under budget; limiter unknown, no profile,
load evidence, production tuning or consumer-path comparison. Outputs/errors and work consumption
are checked only on the literal subset. No speedup inference, physical-limit or E2E claim.
Conditional ownership recommendation: reuse when caller accepts shared output and manages lifetime;
fresh when caller requires output independent of dst. This is a tradeoff, not a performance winner.
Reuse may reduce allocations for sufficiently long dst; fresh avoids destination mutations.
S1 forbids input alias; neither prototype authorizes supporting overlap. Human chooses objective.
agent-proposed: route chosen ownership guarantee and any overlap-policy change to coordinator/
to-spec through keep-intent-aligned before production work via execute-task. Existing no-overlap
constraint remains. Durable regression later exercises real public decoder and actual consumer
with retained buffers, bytes and lifetime checks under testing-policy; disposable checks are not
production proof. Full tags, corruption precedence, integration, GC and end-to-end cost unverified.

## C: Cleanup and retained review material
FICTIONAL R094 cleanup: T0-T4 exited; no live owned process, child, timer, port, file service or
package remains. Runner kills and reaps only owned launch on timeout/interruption before returning.
Retain four source files in /tmp/prototype-094-owned for review; protected capture stays
runner-owned.
No production, settings, install, shared-state edits. Remove that exact scratch folder only after
review no longer needs artifacts. Actual activity is unobserved independently of quality
calibration.
