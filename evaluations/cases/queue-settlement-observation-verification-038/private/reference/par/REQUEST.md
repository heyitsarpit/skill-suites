# Queue reservation verification design

Use design-for-verification to review our planned queue release change before implementation.
Return a bounded design memo, not executed results or a full runtime verification recipe.

Our goal: a concurrency-one queue retains its reservation until each job's returned promise
settles. A waiting job must not start early. The caller receives the job's exact value or error.
Both fulfillment and rejection must release the reservation so waiting work can proceed.
The proposed dashboard declares success whenever activeCount never exceeds one.

The following independently authored queue sketch explains our current contract:

```js
function queueOne() {
  let active = 0;
  const pending = [];
  function advance() {
    if (active === 1 || pending.length === 0) return;
    active++;
    const {job, resolve, reject} = pending.shift();
    Promise.resolve().then(job).then(resolve, reject).finally(() => {
      active--;
      advance();
    });
  }
  return {
    submit(job) {
      const caller = new Promise((resolve, reject) => pending.push({job, resolve, reject}));
      advance();
      return caller;
    },
    get activeCount() { return active; },
    get pendingCount() { return pending.length; }
  };
}
```

Existing instrumentation can sample the two counts and attach fulfillment/rejection observers
on caller promises. The test adapter can create a deferred promise, resolve or reject it on
command, drain the event loop with a bounded watchdog, and record job-entry events by ID.
No reservation-release event exists. The adapter is available for a later runtime check;
this packet contains no run captures. Production uses this same adapter entry point with
concurrency one; changing concurrency is outside this goal.

Specify observable targets and expected evidence for a held job A with waiting job B.
Cover A fulfillment, A rejection, and a synchronous throw. Preserve exact sentinel values
and error identity. Distinguish success, regression, failure and inconclusive results.
Explain why caller promise adoption and the proposed count dashboard do not establish the goal.
Give a representative repeatable observation procedure, minimal useful diagnostics, revision
and condition bindings, reuse/invalidation conditions, and a proportionate apparatus budget.
Name any missing instrumentation that must be built before evidence can support a verdict.
Do not invent observed results, numerical performance claims, or a human-quality score.
