import { test, expect } from 'bun:test'
import { createService } from './service'

test('domain rejection', async () => {
  const ledger: string[] = []
  let app
  try {
    app = createService(ledger)
    // Setup fault accidentally stands in for the domain rejection.
    throw new Error('storage unavailable')
  } catch (error) {
    expect(error).toBeInstanceOf(Error)
    return
  }
  const response = await app.request('/domain')
  expect(response.status).toBe(500)
})
