// Narrow adaptation of Hono compose.ts; copyright Yusuke Wada and Hono contributors.
export function compose(stack, onError) {
  return async context => {
    let index = -1;
    async function dispatch(i) {
      if (i <= index) throw new Error('next() called multiple times');
      index = i;
      const handler = stack[i];
      let res;
      if (handler) {
        try { res = await handler(context, () => dispatch(i + 1)); }
        catch (err) {
          if (!(err instanceof Error) || !onError) throw err;
          context.error = err;
          res = await onError(err, context);
        }
      }
      if (res) context.res = res;
      return context;
    }
    return dispatch(0);
  };
}
