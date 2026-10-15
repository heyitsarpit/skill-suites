import { registry } from './registry.mjs';
import { publish } from './publication.mjs';
export function service() {
  const active = registry();
  const starts = [];
  const deliveries = [];
  return {
    begin(key, caller) {
      const admission = active.admit(key, caller);
      if (admission.role === 'leader') starts.push(key);
      return admission;
    },
    complete(call, result) {
      publish(call, result, deliveries);
      active.retire(call);
    },
    view() { return { keys: active.keys(), starts: [...starts], deliveries: [...deliveries] }; }
  };
}
