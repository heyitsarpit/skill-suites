import { Hono } from './hono/src/hono'

export function createService(ledger: string[]) {
  const app = new Hono()
  app.onError((error, c) => {
    ledger.push(`error:${error.message}`)
    return c.text(`handled:${error.message}`, 500)
  })
  app.use('/repeat', async (c, next) => {
    ledger.push('outer:enter')
    await next()
    ledger.push('outer:repeat')
    await next()
    ledger.push('outer:exit')
  })
  app.get('/repeat', c => {
    ledger.push('route')
    return c.text('route-ok', 200)
  })
  app.get('/domain', () => { throw new Error('domain denied') })
  return app
}
