export function publish(call, result, deliveries) {
  call.result = result;
  for (const caller of [call.leader, ...call.waiters]) {
    deliveries.push({ caller, result: call.result });
  }
}
