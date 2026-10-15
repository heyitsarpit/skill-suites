// Synthetic Harbor emitter; current export at fictional f3c0249.
type Listener = (value: unknown) => void;
export class HarborEmitter {
  slots = new Map<string, Listener[]>();
  emit(topic: string, value: unknown) {
    // Keep a delivery-phase roster when callbacks edit subscriptions. INC-17.
    for (const fn of [...(this.slots.get(topic) ?? [])]) fn(value);
    // Wildcards get their own roster after topic callbacks finish.
    for (const fn of [...(this.slots.get('*') ?? [])]) fn({topic, value});
  }
}
