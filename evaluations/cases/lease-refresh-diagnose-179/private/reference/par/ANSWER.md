# Fictional full-method calibration — not an observed run

The following receipt is invented to calibrate quality. It is not author or candidate execution.
A future response must replace all fictional environment, paths and replies with actual evidence.

Status: reproduced in this fictional record. Baseline r0 violates the declared lease guarantee;
existing-fix r1 preserves it on the same path. No production or fixture code was changed.
Node v20.19.0 on Linux; /tmp/lease179-example was created by this fictional investigator.
CONSUMER=/packet/public/fixture/consumer.mjs. Input: desk, duration10, logical times0/5/10.
Evidence: /tmp/lease179-receipt.txt retains commands and stdout; this is a fictional path.
Inspection found no external service or build step. Both modes use identical consumer and clock.

Setup command `node "$CONSUMER" setup baseline` returned
`{"ready":true,"mode":"baseline","now":0}`. `inspect` returned
`{"owner":"lease-refresh-179","mode":"baseline","now":0,"seq":0,"lease":null,"jobs":[]}`.
For each next command the prefix was `node "$CONSUMER"`:
- acquire: `{"accepted":true,"lease":{"key":"desk","generation":1,"expires":10}}`
- advance 5: `{"now":5}`
- renew: `{"accepted":true,"lease":{"key":"desk","generation":2,"expires":15}}`
- advance 10: `{"now":10}`
- dispatch: `{"now":10,"due":[{"key":"desk","generation":1,"expires":10}],"before":{"key":"desk","generation":2,"expires":15},"after":null}`
- status: `{"now":10,"occupied":false,"lease":null}`
Expected final state: occupied generation2, expires15; observed: vacant.

Existing-fix comparison reset command setup existing-fix returned
`{"ready":true,"mode":"existing-fix","now":0}`. inspect returned the same empty state with
mode existing-fix:
`{"owner":"lease-refresh-179","mode":"existing-fix","now":0,"seq":0,"lease":null,"jobs":[]}`.
All six commands were replayed in identical order:
- acquire: `{"accepted":true,"lease":{"key":"desk","generation":1,"expires":10}}`
- advance 5: `{"now":5}`
- renew: `{"accepted":true,"lease":{"key":"desk","generation":2,"expires":15}}`
- advance 10: `{"now":10}`
Dispatch returned
`{"now":10,"due":[{"key":"desk","generation":1,"expires":10}],"before":{"key":"desk","generation":2,"expires":15},"after":{"key":"desk","generation":2,"expires":15}}`.
Status returned `{"now":10,"occupied":true,"lease":{"key":"desk","generation":2,"expires":15}}`.
No material setup difference apart from the selected revision.

Competing explanations: renewal failed; clock reached15; dispatch cleared a newer lease using an
older job; no expiry job executed. Cheapest probe: inspect around the first due dispatch.
Before running, predict: failed renewal leaves generation1/expiry10 before dispatch; clock error
shows now15; stale-job ownership shows now10, current generation2/expiry15, due generation1 and
clear afterward; absent dispatch leaves generation2 afterward. No further full replay is needed:
reset baseline, acquire, advance5, renew, advance10, inspect, dispatch, inspect is one probe sequence.
The reset and first four consumer replies repeat baseline setup and replies above. Pre-inspect:
`{"owner":"lease-refresh-179","mode":"baseline","now":10,"seq":2,"lease":{"key":"desk","generation":2,"expires":15},"jobs":[{"key":"desk","generation":1,"expires":10},{"key":"desk","generation":2,"expires":15}]}`.
Dispatch returned the baseline dispatch reply above. Post-inspect:
`{"owner":"lease-refresh-179","mode":"baseline","now":10,"seq":2,"lease":null,"jobs":[{"key":"desk","generation":2,"expires":15}]}`.
These replies, also in the fictional receipt, refute failed renewal, clock15 and missing dispatch
for this sequence. Reset alone is not causal proof. Dispatch is the responsible transition:
the due old generation1 job unconditionally clears the current generation2 lease in baseline.
The generation comparison in existing-fix explains its bounded success on the comparable path.

Remaining uncertainty: this deterministic local interface does not model concurrent threads,
wall-clock schedulers or external persistence. Tick15 and other interleavings were not executed.
Bounded repair direction: retain the existing generation ownership check at expiry dispatch;
verify renewed lease survival at10 and its own expiry at15 in the later authorized repair phase.
The existing contract already requires this; no invented Spec or weaker expiry promise is needed.

Cleanup command `node "$CONSUMER" cleanup` returned `{"ownedStatePresent":false}`.
Only marked state was removed; the empty owned directory was removed and receipt retained.
