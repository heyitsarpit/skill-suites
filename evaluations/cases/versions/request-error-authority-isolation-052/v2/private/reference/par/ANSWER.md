# Proposed replacement `request.test.ts` and assessment

```ts
import { test, expect } from 'bun:test'
import { createService } from './service'

function setup() {
  const ledger: string[] = []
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

test('repeated next reports an error after route finalization', async () => {
  const { app, ledger } = setup()
  const response = await app.request('/repeat')
  expect(response.status).toBe(500)
  expect(await response.text()).toBe('handled:next() called multiple times')
  expect(ledger).toEqual([
    'outer:enter', 'route', 'outer:repeat', 'error:next() called multiple times'
  ])
})
```

The current domain test catches an injected setup error and returns before making a request, so its
generic `Error` assertion cannot establish C2. This proposal lets setup fail normally and observes
the actual request response and per-request ledger. The repeated-next check exercises the service's
real Hono route and middleware path. Pinned `compose.ts` rejects the second dispatch, catches the
error through the configured owner, and assigns its response even though the route response already
finalized the Context. The exact response assertions catch a regression that leaves `route-ok` visible
while the error ledger still looks correct. This is module integration, not deployed full E2E; the
external storage, server transport, and runtime are outside the packet.

Keep `legacy.test.ts` unchanged. Its expected 200/`route-ok` conflicts with accepted C1. The report
has no command, runtime or source revision, response, or ledger, so it is unverified. Return it to the
contract owner with those reproduction details and the conflict; the test alone does not authorize a
new guarantee or an expectation rewrite. No tests, source, package, or product were installed or run.
