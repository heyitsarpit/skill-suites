export type Response = { status: number; body: string };
export type Context = { error?: Error; response?: Response };
export type Next = () => Promise<void>;
export type Middleware = (c: Context, next: Next) => Promise<void | Response>;
export type OnError = (err: Error, c: Context) => Promise<Response>;
export async function dispatch(c: Context, stack: Middleware[], onError: OnError) {
  let last = -1;
  async function run(index: number): Promise<void> {
    if (index <= last) throw new Error("next repeated");
    last = index;
    const handler = stack[index];
    if (!handler) return;
    let response: void | Response;
    let failed = false;
    try {
      response = await handler(c, () => run(index + 1));
    } catch (err) {
      if (!(err instanceof Error)) throw err;
      response = await onError(err, c);
      failed = true;
    }
    if (response && (!c.response || failed)) c.response = response;
  }
  await run(0);
  return c.response;
}
export type AuditRow = { outcome: "success" | "failure"; message?: string };
export async function handleRequest(throwing: boolean) {
  const c: Context = {};
  const rows: AuditRow[] = [];
  const seen: Array<Error | undefined> = [];
  const audit: Middleware = async (ctx, next) => {
    await next();
    rows.push(ctx.error ? { outcome: "failure", message: ctx.error.message }
                        : { outcome: "success" });
  };
  const endpoint: Middleware = async () => {
    if (throwing) throw new Error("storage unavailable");
    return { status: 200, body: "ok" };
  };
  const onError: OnError = async (_err, ctx) => {
    seen.push(ctx.error);
    return { status: 503, body: "retry" };
  };
  const response = await dispatch(c, [audit, endpoint], onError);
  return { response, rows, seen };
}
