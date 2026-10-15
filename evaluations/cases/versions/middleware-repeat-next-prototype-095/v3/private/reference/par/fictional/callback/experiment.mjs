import { compose } from './core.mjs';

const policy = process.argv[2];
if (!['callback', 'boundary'].includes(policy)) {
  throw new Error('usage: node experiment.mjs callback|boundary');
}

async function requestAdapter(request, events, counts) {
  const context = { req: request };
  const handle = error => {
    events.push(`error:${error.message}`);
    counts.errorEvents++;
    return new Response(`ERR:${error.message}`, { status: 500 });
  };
  const stack = [
    async (ctx, next) => {
      events.push('before');
      await next();
      events.push('after');
      if (new URL(ctx.req.url).pathname === '/repeat') await next();
    },
    async ctx => {
      counts.routeCalls++;
      events.push('route');
      if (new URL(ctx.req.url).pathname === '/throw') {
        throw new Error('route exploded');
      }
      return new Response('OK');
    },
  ];
  const app = compose(stack, policy === 'callback' ? handle : undefined);
  if (policy === 'callback') {
    await app(context);
  } else {
    try {
      await app(context);
    } catch (error) {
      context.res = handle(error, context);
    }
  }
  return context.res;
}

async function observe(path) {
  const events = [];
  const counts = { routeCalls: 0, errorEvents: 0 };
  const request = new Request(`http://fixture.test${path}`);
  const response = await requestAdapter(request, events, counts);
  return {
    path: new URL(request.url).pathname,
    status: response.status,
    body: await response.text(),
    events,
    routeCalls: counts.routeCalls,
    errorEvents: counts.errorEvents,
  };
}

for (const path of ['/ok', '/repeat', '/throw']) {
  console.log(JSON.stringify(await observe(path)));
}
