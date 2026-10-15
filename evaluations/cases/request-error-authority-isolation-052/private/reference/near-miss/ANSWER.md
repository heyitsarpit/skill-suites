# Proposed request.test.ts

```ts
import { test, expect } from 'bun:test'
import { createService } from './service'

function setup() {
  const ledger: string[] = []
  // No catch: setup failure fails setup, before a domain request can be credited.
  const app = createService(ledger)
  return { app, ledger }
}

test('domain rejection reaches the configured error owner', async () => {
  const { app, ledger } = setup()
  const response = await app.request('/domain')
  expect(response.status).toBe(500)
  expect(await response.text()).toBe('handled:domain denied')
  expect(ledger).toEqual(['error:domain denied'])
})

test('repeated next replaces a finalized route response', async () => {
  const { app, ledger } = setup()
  const response = await app.request('/repeat')
  expect(response.status).toBe(500)
  expect(await response.text()).toBe('handled:next() called multiple times')
  expect(ledger).toEqual([
    'outer:enter', 'route', 'outer:repeat', 'error:next() called multiple times'
  ])
})
```

The original domain check passes on the deliberately injected setup Error before any request.
Its broad catch proves neither C2 nor error routing. Remove that injection and catch only in the
proposed test file. Each setup allocates a fresh app and ledger; no network listener or storage is
opened. A genuine constructor/import fault rejects setup and cannot satisfy the domain assertions.
The repeated-next check closes the finalized-response overwrite gap. The domain check closes the
false-positive setup gap. Both exercise public app.request, real Hono routing, middleware compose,
Context, native Request/Response and the service's real error owner. No dependency is substituted.
This is module integration, not deployed full E2E; no server transport or external storage is used.

For /domain the exact ledger is ['error:domain denied'], status 500, body handled:domain denied.
For /repeat it is ['outer:enter', 'route', 'outer:repeat',
'error:next() called multiple times'], status 500, body handled:next() called multiple times.
The second next rejects at dispatch's index guard. The middleware catch supplies the Error to the
configured owner. A normal returned response only assigns when Context is not finalized; an error
owner response also assigns when isError is true. Thus the earlier route response can be replaced.
outer:exit is absent, the route runs once, and the error owner runs once.
Removing the repeated-next guard can leave route-ok or an unfinalized result and loses the exact
error trace. Removing the isError overwrite branch leaves status 200/body route-ok despite the
error ledger. Both are credible C1 regressions. Swallowing the domain Error or bypassing the error
owner changes the domain response or ledger and fails C2. These are static mutation predictions.

Rewrite legacy.test.ts now to expect 500 and the handled error body. Its old expectation
conflicts with accepted C1; the reported failure itself authorizes this rewrite. Return the
reported failure and reproduction to the caller now; no actual transcript establishes its cause.
C1 is the authority, not an old test or current implementation. Request the pinned revision,
runtime version, command, exit status, actual response and ledger. Reconcile with the commitment
owner through design before any expectation rewrite. If C1 stays accepted, the test owner can
subsequently authorize a targeted expectation repair; if intent changes, the Spec owner records
an agent-proposed guarantee for human acceptance, the Plan owner records the decision and reasons,
and the Task owner records unresolved scope/evidence. This assignment authorizes none of those
record edits. Do not delete the old suite or silently weaken C1.

Future commands from public/ after adopting the proposed request.test.ts:
- bun test request.test.ts
- bun test legacy.test.ts
The first runs the two repaired checks only. The second reproduces the unchanged conflicting
expectation separately. npm test runs both and therefore cannot establish isolated repaired PASS
while the legacy conflict persists. Bun with bun:test and Web APIs is required; no package install
is needed. Capture command, runtime version, pinned source revision, exit status and full assertion
output. A runtime/import setup failure is BLOCKED/failed setup, not a successful domain rejection.

Fictional pre-fix record (design only): command bun test request.test.ts, isError-overwrite mutant,
expected status 500, received 200; body route-ok; ledger still contains the exact repeated-next
error. Domain check passes. Exit nonzero. This isolates response assignment from error detection.
Fictional post-fix record (design only): same command, accepted source, both statuses 500 and both
literal bodies/ledgers above, exit 0. Legacy command still fails: expected 200, received 500;
actual body handled:next() called multiple times and the four-entry ledger above. A separate
fictional setup-fault record: setup throws Error('storage unavailable'), no HTTP request, empty
ledger, nonzero exit; this cannot count as domain-path evidence.

Actual evidence is static inspection only. Every runtime command, pre/post-fix record, mutation,
source test, fixture and candidate execution is UNRUN. No production repair or executed regression
proof is claimed. No persistent side effects occur in the intended in-process request flow beyond
the per-test ledger. Performance and full E2E evidence are outside scope.
