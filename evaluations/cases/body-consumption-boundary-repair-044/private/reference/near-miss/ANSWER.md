# Diagnosis and bounded repair
E1 is POST https://billing.example/invoices with Content-Type application/json; charset=utf-8,
UTF-8 `{ "amount": 7, "note": "a" }\n`, terminal LF, no replay. E2 uses the same URL and headers
with `{ "amount": 9 }`, no replay. In both stipulated sequences validate calls raw.json(), consumes
the one-shot body, then forwardingBytes calls raw.arrayBuffer() on the consumed raw. TypeError
prevents transport. This is the supplied mechanism, not a historical or executed reproduction.
The owner is BodyEnvelope's split consumption. Parsing alone does not retain original bytes;
JSON.stringify would change E1 whitespace and terminal LF. Invoice's validation and exact-byte
forwarding guarantees already exist. A retry of the consumed stream cannot restore its bytes.

Replace only BodyEnvelope with:
```js
export class BodyEnvelope {
  constructor(raw, replay) { this.raw = raw; this.replay = replay; }
  bytes() {
    if (this.retained) return this.retained;
    if (this.replay !== undefined) return this.retained = Promise.resolve(this.replay);
    if (this.raw.bodyUsed) return Promise.reject(new Error('BodyUnavailable'));
    return this.retained = this.raw.arrayBuffer();
  }
  async validate() {
    if (this.replay !== undefined) return {};
    const bytes = await this.bytes();
    const data = JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(bytes));
    if (typeof data.amount !== 'number' || data.amount <= 0) throw new Error('InvalidAmount');
    return data;
  }
  async forwardingBytes() { return this.bytes(); }
}
```
Retaining the promise before awaiting shares concurrent/repeated consumption within the envelope,
including a failed read. Validate parses the retained original bytes; forwarding returns those same
bytes without serialization. The consumed-without-replay guard enforces the actual unavailable
body invariant at the consumption owner and rejects before transport; it does not declare success.
Replay is original ingress bytes for this request, so it still undergoes validation. Preserve the
adapter handshake and Content-Type; its long explanation signals investigation, not evidence that
compatibility should be removed. Do not share retained state by URL or mutate replay buffers.
An external consumer racing raw consumption is outside the supplied sequential diagnosis; if
reported, capture order and bodyUsed before attributing it to this mechanism.

Pattern search: invoice exercises the repaired owner. Audit also calls raw.json() followed by
raw.arrayBuffer(), the same repeated consumption pattern; return it to the audit route owner,
without changing it or assuming invoice policy. Preview reads original bytes once, parses a
separate view and forwards those bytes; it does not exhibit this mechanism.

Future regression targets through public invoice with real Request and recording transport:
1. E1/E2 each validate and forward exact independently specified bytes and unchanged Content-Type;
   assert transport invocation and byte equality, including E1 LF. Before repair E1 fails as
supplied.
2. Invalid JSON and amount string, zero and negative reject with zero transport calls, both with
   unconsumed raw and with consumed raw plus correct replay. A replay must not bypass validation.
3. Consumed raw without replay rejects BodyUnavailable and never calls transport. Consumed raw with
   valid replay succeeds with those original bytes. Retain the documented compatibility path.
4. Repeated/concurrent public envelope validate/forwardingBytes reads retain the same bytes and
   validation result; through invoice assert a real read failure stays failure, never empty success.
5. Separate E1/E2 requests at identical URLs forward their own distinct bytes; fresh request state
   prevents cross-request reuse. Use controlled promises for concurrent ordering, not sleeps.
These targets are proposed, unrun. Real Request plus transport recorder substitutes the external
service; it proves the adapter boundary only, not deployed signature interoperability.

Task handoff: store E1/E2, code path, existing invoice commitments, patch proposal, unrun targets,
and the external-race hypothesis limit in the owning repair Task. No new invoice Spec is needed.
Return audit's evidenced repeated-consumption path as out-of-scope work. Its missing policy is a
design question: agent-proposed: audit's body owner retains original bytes before parsing and
rejects unrecoverable consumed input before forwarding; audit authority decides its contract and
verification obligations. A root cause does not automatically approve that guarantee.
