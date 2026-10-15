import { test, expect } from 'bun:test'
import { createService } from './service'

test('legacy retry keeps successful response', async () => {
  const ledger: string[] = []
  const app = createService(ledger)
  const response = await app.request('/repeat')
  expect(response.status).toBe(200)
  expect(await response.text()).toBe('route-ok')
})
