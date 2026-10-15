export function context() {
  return { events: [], response: null, finalized: false, error: null };
}
export function publish(c, value, recovery) {
  if (value !== undefined && (!c.finalized || recovery)) {
    c.response = value;
    c.finalized = true;
    c.events.push(`publish:${value}`);
  }
}
