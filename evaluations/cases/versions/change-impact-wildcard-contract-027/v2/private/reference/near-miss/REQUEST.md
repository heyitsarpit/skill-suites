# Assess an unapplied wildcard diff before approval

Use change-impact on proposal.diff and P1 in fixture/contract.md. Return the complete five-section
assessment:
what it does/reuse; pivotal facts and evidence levels; confirmed risks; cleared risks;
remaining checks. Do not implement P1 or create Plan/Spec/Task files.
Cite actual fixture file:line anchors. Include likelihood, impact and a discriminating check
for consequential risks. Separate supported declarations from consumer inventory evidence.
Return C1/P1 implications to the caller as proposed intent changes, not accepted guarantees.

Inventory proposal.diff: added, changed and deleted symbols in runtime and declarations.
Inspect implicit behavior changes, including raw-payload deletion, reference identity, undefined
payload shape, synchronous ordering and the default options path. Relate each to C1 and consumers.
The baseline files remain current; the diff is concrete proposed bytes, not executed behavior.

Trace these binding vectors statically, without claiming execution:
V1: emit('paid', p) with p={cents:120}, billing then audit subscribed. Derive billing, audit
identity and consumeAudit values today and under P1 with options={traceId:'t7'}.
V2: emit('ping', undefined) with audit subscribed and proposed traceId='t7'. Derive both arguments.
V4: emit('paid', p) without options under the diff. Derive traceId and whether C1 survives.
V3: A JavaScript plugin unavailable in this packet may read wildcard argument two directly.
State what local evidence does and does not prove about that plugin; do not invent its behavior.
Choose the cheapest discriminating evidence request/check before an in-place compatibility claim.

Supply a runnable future baseline probe importing fixture/emitter.mjs and fixture/consumers.mjs.
Assert V1 and V2 through public on/emit and consumeAudit, including identity and synchronous output.
Give its exact command from the public packet root. Do not run it in this authoring exercise.
The probe can establish only current local behavior; future P1 and external migration need separate
checks. The diff is not applied: do not apply it or manufacture a changed emitter to claim P1 proof.
Source-level walkthroughs are evidence; no model/source/fixture/harness/workload runs are allowed.
Performance/work-reduction and incident-root-cause lenses are N/A; verifiability applies.
