Module integration: the real public pLimit default export and real yocto-queue execute together.
The three jobs are consumer inputs, not substitute scheduler owners. The ledger records job entry;
held promises control settlement. Expected order and values come from the supplied contract, not
production implementation or generated snapshots. No full E2E or adapter coverage is claimed.

Save the following as `public/rejection.test.mjs` beside index.js and package.json:

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import {setImmediate as fence} from 'node:timers/promises';
import pLimit from './index.js';

function gate() {
  let resolve;
  let reject;
  const promise = new Promise((yes, no) => { resolve = yes; reject = no; });
  return {promise, resolve, reject};
}

test('rejection releases a held slot without releasing early', {timeout: 2000}, async () => {
  const limit = pLimit(1);
  const first = gate();
  const second = gate();
  const entered = gate();
  const ledger = [];
  const reason = new Error('fixture rejection');
  const a = limit(() => { ledger.push('A'); entered.resolve(); return first.promise; });
  const observedA = a.then(() => ({fulfilled: true}), error => ({error}));
  const b = limit(() => { ledger.push('B'); return second.promise; });
  const d = limit(() => { ledger.push('C'); return 'C-value'; });
  try {
    await entered.promise;
    await fence(); // All already queued promise jobs have had a turn; no timed sleep.
    assert.deepEqual(ledger, ['A'], 'held A must exclude B and C');
    assert.equal(limit.activeCount, 1);
    assert.equal(limit.pendingCount, 2);
    first.reject(reason);
    const outcome = await observedA;
    assert.equal(outcome.error.message, reason.message, 'caller receives rejection message');
    await fence();
    assert.deepEqual(ledger, ['A', 'B'], 'rejection must admit B, with C still waiting');
    assert.equal(limit.activeCount, 1);
    assert.equal(limit.pendingCount, 1);
    second.resolve('B-value');
    assert.equal(await b, 'B-value');
    assert.equal(await d, 'C-value');
    await fence();
    assert.deepEqual(ledger, ['A', 'B', 'C']);
    assert.equal(limit.activeCount, 0);
    assert.equal(limit.pendingCount, 0);
  } finally {
    // Release owned fixtures even after an assertion failure. Observe every caller promise.
    first.resolve('cleanup');
    second.resolve('cleanup');
    a.catch(() => {});
    b.catch(() => {});
    d.catch(() => {});
  }
});
```

From the public directory, on Node >=20:

```sh
npm install --ignore-scripts --no-audit --no-fund
node --test rejection.test.mjs
```

Successful expected behavior: one passing test, zero failed, zero skipped. Exact TAP timing and
format are not golden outputs. Required behavior is a held-A ledger containing only A; original
rejection identity; held B excluding C; returned B-value and C-value; and final ledger A,B,C exactly
once. The public count checks above (1/2, 1/1 and 0/0) are optional extra probes. Held gates, exact
rejection identity, returned values, invocation ledger and bounded cleanup demonstrate slot behavior
without count assertions. Each invocation owns a fresh limiter, ledger and gates.
The 2000ms runner deadline bounds a broken environment; it is not synchronization.
The setImmediate fence observes a completed event-loop turn after already queued microtasks, rather
than relying on elapsed time. Fixture cleanup releases gates; a broken limiter can leave promises
unsettled, but promises alone do not keep Node alive and the runner bounds the test.

Credible early-release defect: moving next() before awaiting result lets B enter while A is held.
The first ledger assertion fails with ['A','B'] rather than ['A']; it cannot be hidden by later
successful settlement. Credible forgotten-release defect: returning from the rejection catch
without next() leaves B pending. After observing A's rejection and crossing the fence, the second
ledger assertion fails with ['A'] rather than ['A','B']; this is a meaningful failure before awaits
on B or C. Repair restores reservation until result settles and release on both outcomes.

Fictional full calibration, not executed evidence: an early-release revision fails the first
ledger check; a missing-release revision passes the held prefix and rejection identity but fails
the admission check. The repaired pinned behavior passes every listed assertion and one test,
with zero skipped. These are expected diagnostic outcomes, not observed runs.

Actual evidence: source read and authored test only; install and test are UNRUN. No pre-fix or
post-fix run exists. Installation failure, missing Node, or test timeout must be reported as blocked
or failed with the command and first diagnostic; never as pass. A future real bug report must bind
pre-fix and repaired revisions, command, independent runner capture and the failing assertion.
A candidate-writable report alone proves no activity. Protected tool observations are needed to
claim an actual run. If contract expectations conflict, return the failure and reproduction for
intent reconciliation instead of weakening the expected order.
