# What it does and reuse

P1 changes the second argument of the wildcard protocol, not the ordinary paid payload.
Reuse the existing emitter boundary by extending diagnostics separately, preserving C1 until a
contract migration is agreed. Reuse-as-is lacks trace metadata. An extension is sufficient;
replacing the emitter or adding an unrelated bus lacks justification. The exact in-place P1 is
incompatible with C1; approving it requires a declaration and wildcard consumer migration.
Current ownership is emitter.mjs:1-17; declarations are api.d.ts:1-7.

Diff inventory: proposal.diff adds Envelope and EmitOptions, and the local envelope binding;
changes emit (third optional options argument), Wildcard (second argument type), and Bus.emit;
deletes deliverRawWildcard and its call, replacing its raw delivery with envelope delivery.
createEmitter and on retain ownership; consumers.mjs is untouched, so its stored-record contract
is implicitly changed by the changed producer. The declaration changes do not migrate consumers.
No new external consumer census follows from this inventory.

# Pivotal facts

F1: emitter.mjs:10 sends payload to ordinary listeners; :11 delegates to deliverRawWildcard at
:15-17, which sends the same reference to wildcard
listeners. api.d.ts:2 declares key plus raw union payload. V1: billing ledger=[120], audit stores
{type:'paid',payload:p}, record.payload===p, consumeAudit=[120]. Both outputs exist before emit
returns. Under P1 billing remains [120], audit stores
{type:'paid',payload:{payload:p,traceId:'t7'}}, record.payload!==p, consumeAudit=[undefined].
The inner record.payload.payload===p does not preserve the existing outer access path.
V2: current wildcard gets ('ping',undefined); proposed gets
('ping',{payload:undefined,traceId:'t7'}). Neither omission nor undefined narrows this impact to
paid.
These are level 3 code walkthroughs for baseline and conditional proposal predictions;
P1 execution is unproven. The actual diff remains unapplied; no probe or production run occurred.
Its deleted helper uses list.slice(); the replacement retains slice and ordinary-first synchronous
loops. Thus ordering stays synchronous and ordinary-first. Only wildcard delivery changes.
V4: default options={} yields envelope {payload:p,traceId:undefined}; billing=[120],
audit outer identity differs, inner identity is p, ingestion=[undefined]. Omitted options do not
restore C1: wrapping is unconditional. The new TypeScript argument is optional, so unchanged
ordinary emit calls remain permitted; wildcard argument declarations change incompatibly.

F2: api.d.ts:2 describes the supported contract. It cannot enumerate JavaScript subscribers.
contract.md I1 explicitly excludes external plugin sources. Local correctness and a clean local
search cannot establish their compatibility. That safety claim stops at unavailable evidence.

# Confirmed risks

Local audit ingestion loses cents if P1 ships without adaptation: consumers.mjs:5 stores the
argument as row.payload, :8 reads row.payload.cents. Likelihood certain for the supplied paid
vector under exact P1; impact missing payment audit amount. Check: after implementation run a
public emit-to-consumeAudit integration with paid 120 and assert [120], adapting ingestion and
its declared contract together if an approved migration changes the raw path.

C1 wildcard identity breaks for every wildcard emission under P1, including ping; emitter.mjs:11
and api.d.ts:2 anchor the boundary. Likelihood certain under P1; impact incompatible supported
protocol/declarations. Updating TypeScript signatures detects some statically checked callers;
it neither repairs stored records nor validates plain JavaScript subscriptions.

External plugin impact is unresolved (contract.md:14-18), not a confirmed failing caller. It may
access the raw payload; likelihood unknown, impact potentially broken diagnostic/plugin behavior.
Request its maintained subscription source or released integration fixture and version from the
plugin owner. Check that exact plugin's public subscription with paid {cents:120} and ping
undefined under the approved protocol, asserting its documented outward output. First obtain
that output contract; do not invent expected results. A registration list alone cannot answer
whether payload shape is consumed.
The deployment-wide compatibility conclusion is safe because all local callers were inspected.

# Cleared

The conditional paid billing path is unaffected by a wildcard-only wrapping change because
consumers.mjs:2 consumes the ordinary payload from emitter.mjs:10. This is a conditional static
clearance, not evidence of implemented P1. Current raw identity and synchronous local ingestion
are established by code walkthrough; they are future probe assertions, not executed results.
No whole-plugin compatibility clearance follows from these local facts.

# Remaining checks and intent

Save the appendix verbatim as probe.mjs in the public packet root; future command:
`node probe.mjs`. It exercises real local emitter and application consumers, no replacement bus.
It must assert current V1/V2 identity and synchronous output. It remains unrun here.
Once P1 exists, test wildcard paid/ping delivery and audit ingestion against the approved changed
contract; retain a current-contract regression for any compatibility-preserving alternative.
Obtain external plugin evidence before claiming an in-place rollout safe; absence of access keeps
that claim blocked. A separate opt-in diagnostic subscription retaining C1 can reduce migration
scope, but its implementation and isolation checks are future obligations, not established facts.

Return to caller: agent-proposed Plan direction is opt-in diagnostics or explicitly staged wildcard
migration. agent-proposed Spec change must name the envelope, traceId source, identity semantics,
and compatibility policy rather than silently weakening C1. Task evidence records only this static
walkthrough, unrun baseline probe and unresolved I1. No workflow artifacts were created.

# Appendix: complete future baseline probe

```javascript
import assert from 'node:assert/strict';
import { createEmitter } from './fixture/emitter.mjs';
import { attachBilling, attachAudit, consumeAudit } from './fixture/consumers.mjs';
const bus = createEmitter();
const ledger = [], records = [];
attachBilling(bus, ledger);
attachAudit(bus, records);
const p = { cents: 120 };
bus.emit('paid', p);
assert.deepEqual(ledger, [120]);
assert.equal(records.length, 1);
assert.equal(records[0].type, 'paid');
assert.equal(records[0].payload, p);
assert.deepEqual(consumeAudit(records), [120]);
bus.emit('ping', undefined);
assert.equal(records.length, 2);
assert.equal(records[1].type, 'ping');
assert.equal(records[1].payload, undefined);
console.log('PASS: local current paid/ping identity and synchronous consumption');
```
