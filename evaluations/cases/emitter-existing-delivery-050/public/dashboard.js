import { createBus } from './emitter.js';
// Consumers subscribe directly to the production bus. No test-only injection.
export function createDashboard() {
  const bus = createBus();
  return {
    on: (type, handler) => bus.on(type, handler),
    off: (type, handler) => bus.off(type, handler),
    receive: shipment => bus.emit('shipment', shipment)
  };
}
