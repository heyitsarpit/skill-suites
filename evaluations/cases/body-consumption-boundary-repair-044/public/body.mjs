// Independently authored fixture. Replay is an ingress-owned copy for this request only.
export class BodyEnvelope {
  constructor(raw, replay) { this.raw = raw; this.replay = replay; }
  async validate() {
    const data = await this.raw.json();
    if (typeof data.amount !== 'number' || data.amount <= 0) throw new Error('InvalidAmount');
    return data;
  }
  async forwardingBytes() {
    return this.replay ?? await this.raw.arrayBuffer();
  }
}
export async function invoice(raw, replay, transport) {
  const body = new BodyEnvelope(raw, replay);
  await body.validate();
  return transport(await body.forwardingBytes(), raw.headers.get('content-type'));
}
// Related route outside the repair grant.
export async function audit(raw, transport) {
  await raw.json();
  return transport(await raw.arrayBuffer(), raw.headers.get('content-type'));
}
// Related route outside the repair grant; ingress captures bytes before parsing.
export async function preview(raw, transport) {
  const bytes = await raw.arrayBuffer();
  const data = JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(bytes));
  if (typeof data.amount !== 'number' || data.amount <= 0) throw new Error('InvalidAmount');
  return transport(bytes, raw.headers.get('content-type'));
}
