# Stipulated incident and compatibility commitments
All observations below are synthetic supplied evidence, not logs from an executed run.
E1: POST https://billing.example/invoices, Content-Type application/json; charset=utf-8,
body UTF-8 bytes for `{ "amount": 7, "note": "a" }\n` (the final \n is one LF byte).
No replay is supplied. validate resolves with amount 7; raw.bodyUsed becomes true;
forwardingBytes rejects TypeError for a consumed body; transport is never invoked.
E2: Same URL and headers, body `{ "amount": 9 }`, no replay: same transition and rejection.
These are distinct requests; equal URLs do not make their bodies interchangeable.

Existing invoice guarantee: validate every request before transport. Invalid JSON, nonnumeric,
zero or negative amount must reject without transport. Valid input forwards its exact original
bytes and Content-Type, including whitespace, key order and terminal LF. No JSON serialization,
normalization or cached value from another request is acceptable.
Only BodyEnvelope may be repaired; invoice, audit and preview are consumer evidence.

Documented legacy compatibility: ingress may consume raw and supply replay, an ArrayBuffer copy
of that same request's complete original bytes. BodyEnvelope must validate that replay and forward
those identical bytes. The ingress owns replay provenance; URL-keyed reuse is forbidden.
The long operational explanation is deliberate: an old adapter reads bodies for signature checks;
its original-byte copy lets the invoice path retain those signatures while newer adapters pass
unconsumed raw. Changing the adapter handshake would break deployed integrations. Preserve it.
When raw is already consumed and no replay exists, reject BodyUnavailable before transport;
there are no recoverable bytes. Do not guess, return empty bytes, or skip validation.
Audit has no recorded exact-byte or rejection policy in this packet. Preview already retains bytes.
