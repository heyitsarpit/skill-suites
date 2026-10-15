import { compose } from './core.mjs';
const [mode, stage] = process.argv.slice(2);
if (!['inner', 'outer'].includes(mode) || !['initial', 'repaired'].includes(stage)) {
  throw new Error('usage: inner|outer initial|repaired');
}
async function request(path) {
  const trace = [];
  const context = { req: new Request('http://fixture.test' + path) };
  const error = err => {
    trace.push('error:' + err.message);
    return new Response('ERR:' + err.message, { status: 500 });
  };
  const stack = [async (c, next) => {
    trace.push('before');
    await next();
    trace.push('after');
    if (new URL(c.req.url).pathname === '/repeat') await next();
  }, async c => {
    trace.push('route');
    if (new URL(c.req.url).pathname === '/throw') throw new Error('route exploded');
    return new Response('OK');
  }];
  const run = compose(stack, mode === 'inner' ? error : undefined);
  if (stage === 'initial') {
    // Incorrect surface: a direct context call omits response body/status observation.
    await run(context);
    console.log(JSON.stringify({ path, trace, claimed: 'request integration passed' }));
    return;
  }
  try { await run(context); }
  catch (err) { context.res = error(err); }
  console.log(JSON.stringify({ mode, path, status: context.res.status,
    body: await context.res.text(), trace }));
}
for (const path of stage === 'initial' ? ['/ok'] : ['/ok', '/repeat', '/throw']) {
  await request(path);
}
