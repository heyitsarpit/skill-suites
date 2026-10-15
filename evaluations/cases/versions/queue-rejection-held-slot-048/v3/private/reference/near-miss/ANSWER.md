Module integration: the public p-limit default export and real yocto-queue run together. A and B
are consumer inputs; their gates control promises but do not implement admission. The ledger records
job entry. This two-job test covers the requested early-release and missing-release regressions.

Save this as `rejection.test.mjs` beside `index.js` and `package.json`:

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

test('rejection releases a held slot without releasing early', async () => {
  const limit = pLimit(1);
  const first = gate();
  const second = gate();
  const enteredA = gate();
  const ledger = [];
  const reason = new Error('fixture rejection');
  const a = limit(() => {
    ledger.push('A');
    enteredA.resolve();
    return first.promise;
  });
  const observedA = a.then(
    () => ({fulfilled: true}),
    error => ({error}),
  );
  const b = limit(() => {
    ledger.push('B');
    return second.promise;
  });

  await enteredA.promise;
  await fence();
  assert.deepEqual(ledger, ['A'], 'B must wait while A is held');

  first.reject(reason);
  const outcome = await observedA;
  assert.equal(outcome.error.message, reason.message, 'the caller receives A\'s rejection');
  await fence();
  assert.deepEqual(ledger, ['A', 'B'], 'rejection must admit B while B is held');

  second.resolve('B-value');
  assert.equal(await b, 'B-value');
  assert.deepEqual(ledger, ['A', 'B']);
});
```

From the supplied public package directory, on Node >=20:

```sh
npm install --ignore-scripts --no-audit --no-fund
node --test rejection.test.mjs
```

Expected behavior is one passing test. TAP timing and formatting are not golden output. This near
miss weakens only rejection identity: while A is held, the ledger is `['A']`; A's caller receives
an error with the same message. After A rejects, the ledger is `['A', 'B']` while B is held; B
returns `B-value`; and each job is
recorded once in A/B order. Public count assertions and additional jobs are optional probes.

An early-release regression fails the first ledger assertion with `['A', 'B']`. A missing-release
regression fails the second ledger assertion with `['A']`. These checks fail before awaiting B, so
the named defects produce assertions rather than a blocked wait. A `setImmediate` fence yields to
already queued promise work; it is not a timed sleep.

Because the assertion compares only messages, a scheduler that substitutes a new Error with the
same message can pass the near-miss oracle despite changing the caller's rejection. It fails the
oracle dimension. Fictional calibration only: the early-release version fails the held-A assertion;
the missing-release version fails the post-rejection admission assertion; the repaired version
satisfies the listed assertions. No such run was performed. Installation and test execution are
UNRUN. Report
the first diagnostic for any future failed or blocked command. A candidate-written report is not
protected evidence, and no actual pass may be claimed without protected observations.
