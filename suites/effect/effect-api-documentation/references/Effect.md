# `Effect`

Source: [Effect v4 `Effect` API](https://www.effect.website/docs/v4/api/effect/Effect). Examples import modules as needed.

`Effect` describes a lazy computation whose success, typed failure, service requirements, interruption, and concurrency can be composed before execution.

## API index

1. [Effect.Effect](#effecteffect)
2. [Effect.Success](#effectsuccess)
3. [Effect.Error](#effecterror)
4. [Effect.Services](#effectservices)
5. [Effect.sync](#effectsync)
6. [Effect.suspend](#effectsuspend)
7. [Effect.gen](#effectgen)
8. [Effect.map](#effectmap)
9. [Effect.flatMap](#effectflatmap)
10. [Effect.tap](#effecttap)
11. [Effect.all](#effectall)
12. [Effect.zip](#effectzip)
13. [Effect.zipWith](#effectzipwith)
14. [Effect.tryPromise](#effecttrypromise)
15. [Effect.promise](#effectpromise)
16. [Effect.succeed](#effectsucceed)
17. [Effect.fail](#effectfail)
18. [Effect.catch](#effectcatch)
19. [Effect.catchTag](#effectcatchtag)
20. [Effect.mapError](#effectmaperror)
21. [Effect.retry](#effectretry)
22. [Effect.timeout](#effecttimeout)
23. [Effect.sleep](#effectsleep)
24. [Effect.race](#effectrace)
25. [Effect.match](#effectmatch)
26. [Effect.matchEffect](#effectmatcheffect)
27. [Effect.provide](#effectprovide)
28. [Effect.provideContext](#effectprovidecontext)
29. [Effect.service](#effectservice)
30. [Effect.serviceOption](#effectserviceoption)
31. [Effect.contextWith](#effectcontextwith)
32. [Effect.provideService](#effectprovideservice)
33. [Effect.request](#effectrequest)
34. [Effect.acquireRelease](#effectacquirerelease)
35. [Effect.acquireUseRelease](#effectacquireuserelease)
36. [Effect.ensuring](#effectensuring)
37. [Effect.onExit](#effectonexit)
38. [Effect.addFinalizer](#effectaddfinalizer)
39. [Effect.scoped](#effectscoped)
40. [Effect.forkChild](#effectforkchild)
41. [Effect.runPromise](#effectrunpromise)
42. [Effect.runPromiseExit](#effectrunpromiseexit)
43. [Effect.runSync](#effectrunsync)
44. [Effect.runForkWith](#effectrunforkwith)
45. [Effect.fn](#effectfn)
46. [Effect.fnUntraced](#effectfnuntraced)
47. [Effect.callback](#effectcallback)

### Additional known APIs (not expanded)

`isEffect`, `partition`, `validate`, `findFirst`, `findFirstFilter`, `forEach`, `whileLoop`, `succeedNone`, `succeedSome`, `Do`, `bindTo`, `bind`, `failSync`, `failCause`, `failCauseSync`, `die`, `dieSync`, `yieldNow`, `never`, `fromResult`, `fromOption`, `fromNullishOr`, `transposeOption`, `flatten`, `andThen`, `result`, `option`, `exit`, `as`, `asSome`, `asVoid`, `flip`, `catchTags`, `catchReason`, `catchReasons`, `catchCause`, `catchDefect`, `catchIf`, `mapBoth`, `orDie`, `tapError`, `retryOrElse`, `eventually`, `ignore`, `ignoreCause`, `orElseSucceed`, `firstSuccessOf`, `timeoutOption`, `timeoutOrElse`, `delay`, `timed`, `raceFirst`, `raceAll`, `raceAllFirst`, `filter`, `filterMap`, `filterOrElse`, `filterOrFail`, `when`, `context`, `setContext`, `updateContext`, `updateService`, `provideServiceEffect`, `withConcurrency`, `scopedWith`, `acquireDisposable`, `onError`, `cached`, `cachedWithTTL`, `interrupt`, `interruptible`, `onInterrupt`, `uninterruptible`, `uninterruptibleMask`, `forever`, `repeat`, `replicate`, `schedule`, `tracer`, `withTracer`, `makeSpan`, `withSpan`, `forkScoped`, `forkDetach`, `awaitAllChildren`, `fiber`, `fiberId`, `runFork`, `runCallback`

### [Effect.Effect](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L116)

`Effect<A, E, R>` describes a computation that may succeed with `A`, fail with `E`, and require services `R`.

```ts
const program: Effect.Effect<string, never, never> = Effect.succeed("ready");
```

### [Effect.Success](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L173)

Extracts `A`, the success type, from an `Effect` type.

```ts
declare const program: Effect.Effect<number, Error, never>;
type A = Effect.Success<typeof program>; // number
```

### [Effect.Error](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L194)

Extracts `E`, the typed failure type, from an `Effect` type.

```ts
declare const program: Effect.Effect<number, Error, never>;
type E = Effect.Error<typeof program>; // Error
```

### [Effect.Services](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L211)

Extracts `R`, the required services type, from an `Effect` type. The [Effect type recipe](https://github.com/Effect-TS/website/blob/6ee985b191a6e9135fb9853853f300b25ea587ad/apps/web/src/content/docs/v4/getting-started/the-effect-type.mdx) demonstrates extracting `A`, `E`, and `R` together.

```ts
const Logger = Context.Service<{ readonly log: (message: string) => void }>("Logger");
declare const program: Effect.Effect<number, Error, typeof Logger>;
type R = Effect.Services<typeof program>; // typeof Logger
```

### [Effect.sync](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L1141)

Creates a lazy effect from a synchronous computation that does not reject through the typed error channel.

```ts
const now = Effect.sync(() => Date.now());
```

### [Effect.suspend](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L1101)

Defers construction of an effect until the effect runs, which is useful for branching or recursive effect definitions.

```ts
const divide = (a: number, b: number) => Effect.suspend(() =>
  b === 0 ? Effect.fail("division by zero") : Effect.succeed(a / b),
);
```

### [Effect.gen](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L1405)

Builds a readable sequential workflow by yielding `Effect` values.

```ts
const program = Effect.gen(function*() {
  const user = yield* Effect.succeed({ id: "u1" });
  return user.id;
});
```

### [Effect.map](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L2356)

Transforms a successful value while preserving the effect's failure and service requirements.

```ts
const length = Effect.succeed("hello").pipe(Effect.map((value) => value.length));
```

### [Effect.flatMap](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L1958)

Sequences an effectful function without nesting effects.

```ts
const user = Effect.succeed("u1").pipe(
  Effect.flatMap((id) => Effect.succeed({ id })),
);
```

### [Effect.tap](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L2135)

Runs an effectful observation after success while preserving the original success value.

```ts
const observed = Effect.succeed(42).pipe(
  Effect.tap((value) => Effect.log(`value=${value}`)),
);
```

### [Effect.all](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L514)

Runs a collection or record of effects and combines their successful values.

```ts
const config = Effect.all({ host: Effect.succeed("localhost"), port: Effect.succeed(8080) });
```

### [Effect.zip](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L2543)

Runs two effects and combines their successful values into a tuple.

```ts
const pair = Effect.zip(Effect.succeed(1), Effect.succeed("one"));
```

### [Effect.zipWith](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L2602)

Runs two effects and combines their successful values with a function.

```ts
const total = Effect.zipWith(Effect.succeed(2), Effect.succeed(3), (a, b) => a + b);
```

### [Effect.tryPromise](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L943)

Lifts a rejecting or throwing promise computation into the typed error channel.

```ts
const fetchUser = (id: string) => Effect.tryPromise(() => fetch(`/users/${id}`));
```

### [Effect.promise](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L869)

Lifts an asynchronous computation known not to reject into an `Effect`.

```ts
const now = Effect.promise(() => Promise.resolve(Date.now()));
```

### [Effect.succeed](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L973)

Creates an effect that succeeds with a value.

```ts
const ready = Effect.succeed({ status: "ready" as const });
```

### [Effect.fail](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L1478)

Creates an effect that fails with a recoverable, typed error.

```ts
const missing = Effect.fail({ _tag: "MissingUser" as const, id: "u1" });
```

### [Effect.catch](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L2656)

Recovers from any typed failure with a fallback effect while leaving defects outside the typed error channel.

```ts
const recovered = Effect.catch(Effect.fail("missing"), () => Effect.succeed("fallback"));
```

### [Effect.catchTag](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L2703)

Recovers from one tagged error while preserving exhaustive typed error handling.

```ts
const recovered = missing.pipe(
  Effect.catchTag("MissingUser", () => Effect.succeed({ id: "fallback" })),
);
```

### [Effect.mapError](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L3533)

Transforms the typed failure channel while preserving success and service requirements.

```ts
const typed = Effect.fail("missing").pipe(Effect.mapError((message) => new Error(message)));
```

### [Effect.retry](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L4040)

Retries failures according to a `Schedule` policy.

```ts
const retried = Effect.fail("temporary").pipe(Effect.retry(Schedule.recurs(3)));
```

### [Effect.timeout](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L4494)

Interrupts an effect that does not complete before the supplied duration and adds a timeout failure.

```ts
const bounded = Effect.succeed("ready").pipe(Effect.timeout("1 second"));
```

### [Effect.sleep](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L4682)

Suspends the current effect for a duration.

```ts
const wait = Effect.sleep("250 millis");
```

### [Effect.race](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L4827)

Runs two effects and returns the first successful result, interrupting the loser.

```ts
const first = Effect.race(
  Effect.sleep("10 millis").pipe(Effect.as("fast")),
  Effect.sleep("20 millis").pipe(Effect.as("slow")),
);
```

### [Effect.match](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L5318)

Handles success and typed failure with pure functions and returns an effect that cannot fail through its typed error channel.

```ts
const label = Effect.match(Effect.fail("missing"), {
  onFailure: (error) => `error: ${error}`,
  onSuccess: (value) => `value: ${value}`,
});
```

### [Effect.matchEffect](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L5641)

Handles success and typed failure with effectful branches.

```ts
const handled = Effect.matchEffect(Effect.succeed(1), {
  onFailure: (error) => Effect.fail(error),
  onSuccess: (value) => Effect.succeed(value + 1),
});
```

### [Effect.provide](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L5862)

Provides a `Layer` to an effect and removes the layer's services from the effect requirements.

```ts
const Logger = Context.Service<{ readonly log: (message: string) => void }>("Logger");
const program = Effect.service(Logger).pipe(
  Effect.provide(Layer.succeed(Logger, { log: console.log })),
);
```

### [Effect.provideContext](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L5950)

Supplies several services from a `Context` and removes them from the effect's requirements.

```ts
const Logger = Context.Service<{ log: (message: string) => void }>("Logger");
const program = Effect.service(Logger).pipe(
  Effect.provideContext(Context.make(Logger, { log: console.log })),
);
```

### [Effect.service](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L6030)

Reads one required service from the current context.

```ts
const Logger = Context.Service<{ log: (message: string) => void }>("Logger");
const program = Effect.gen(function*() {
  const logger = yield* Effect.service(Logger);
  logger.log("started");
});
```

### [Effect.serviceOption](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L6072)

Reads a service when it is present and returns `Option.none()` when it is absent. Unlike `Effect.service`, the resulting effect has no service requirement, so it is appropriate for optional host capabilities.

```ts
const Metrics = Context.Service<{ readonly count: (name: string) => void }>("Metrics")
const maybeMetrics = Effect.serviceOption(Metrics)
```

### [Effect.contextWith](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L5824)

Derives an effect from the complete current service context.

```ts
const Counter = Context.Service<number>("Counter");
const current = Effect.contextWith((services) => Effect.succeed(Context.get(services, Counter)));
```

### [Effect.provideService](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L6221)

Provides one concrete service implementation directly to an effect.

```ts
const Logger = Context.Service<{ log: (message: string) => void }>("Logger");
const program = Effect.service(Logger).pipe(
  Effect.provideService(Logger, { log: console.log }),
);
```

### [Effect.request](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L8457)

Enqueues a typed `Request` through a `RequestResolver`. The returned effect preserves the request success, error, and service requirement types; batching and completion are owned by the resolver.

```ts
import { Effect, Request, RequestResolver } from "effect"

interface GetUser extends Request.Request<string> {
  readonly _tag: "GetUser"
  readonly id: string
}
const GetUser = Request.tagged<GetUser>("GetUser")
declare const resolver: RequestResolver.RequestResolver<GetUser>

const user = Effect.request(GetUser({ id: "user-1" }), resolver)
```

### [Effect.acquireRelease](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L6545)

Acquires a resource and registers its release action with the current scope.

```ts
const connection = Effect.acquireRelease(
  Effect.succeed("connection"),
  () => Effect.log("closed"),
);
const program = Effect.scoped(connection);
```

### [Effect.acquireUseRelease](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L6677)

Acquires a resource, uses it, and runs release logic whether use succeeds or fails.

```ts
const program = Effect.acquireUseRelease(
  Effect.succeed("connection"),
  (connection) => Effect.succeed(`using ${connection}`),
  (_connection, _exit) => Effect.log("closed"),
);
```

### [Effect.ensuring](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L6777)

Runs a finalizer when an effect that starts execution succeeds, fails, or is interrupted.

```ts
const safe = Effect.ensuring(Effect.succeed("done"), Effect.log("cleanup"));
```

### [Effect.onExit](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L6941)

Runs an effectful cleanup or observation with the source effect's `Exit` value.

```ts
const observed = Effect.onExit(Effect.succeed(42), (exit) => Effect.sync(() => console.log(exit)));
```

### [Effect.addFinalizer](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L6731)

Registers cleanup in the current scope without tying it to a specific resource value.

```ts
const program = Effect.scoped(
  Effect.gen(function*() {
    yield* Effect.addFinalizer(Effect.log("cleanup"));
    return "work";
  }),
);
```

### [Effect.scoped](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L6432)

Creates a scope around an effect and closes it when the effect exits.

```ts
const program = Effect.scoped(
  Effect.acquireRelease(Effect.succeed("resource"), () => Effect.log("released")),
);
```

### [Effect.forkChild](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L8546)

Starts child work in a fiber that remains owned by the parent workflow.

```ts
const program = Effect.gen(function*() {
  const fiber = yield* Effect.forkChild(Effect.succeed(42));
  return yield* Fiber.join(fiber);
});
```

### [Effect.runPromise](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L9020)

Executes an effect and returns its successful result as a Promise; failures reject.

```ts
const result = Effect.runPromise(Effect.succeed(1));
```

### [Effect.runPromiseExit](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L9111)

Executes an effect and resolves with an `Exit` so success and failure remain data.

```ts
const result = Effect.runPromiseExit(Effect.fail("missing"));
```

### [Effect.runSync](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L9219)

Executes an effect synchronously; failure or asynchronous work throws.

```ts
const result = Effect.runSync(Effect.succeed(1));
```

### [Effect.runForkWith](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L8880)

Runs an effect with an explicit service context and returns its running fiber.

```ts
const Logger = Context.Service<{ log: (message: string) => void }>("Logger");
const services = Context.make(Logger, { log: console.log });
const fiber = Effect.runForkWith(services)(Effect.service(Logger));
```

### [Effect.fn](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L13682)

Defines a reusable traced function whose body yields an `Effect` workflow.

```ts
const getLength = Effect.fn("getLength")(function*(value: string) {
  return yield* Effect.succeed(value.length);
});
```

Additional arguments to `Effect.fn` are whole-call transforms. Each transform receives the previous
Effect and the original function arguments, so use them for call-wide annotations, spans, error
classification, retry, timeout, cleanup, or result mapping while keeping the generator body focused.

```ts
const formatLength = Effect.fn("formatLength")(
  function*(value: string) {
    return yield* Effect.succeed(value.length);
  },
  (effect, value) => effect.pipe(Effect.map((length) => `${value}: ${length}`)),
);
```

### [Effect.fnUntraced](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L13563)

Defines the same reusable generator-style function without tracing metadata.

```ts
const getLength = Effect.fnUntraced(function*(value: string) {
  return yield* Effect.succeed(value.length);
});
```

### [Effect.callback](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L1200)

Lifts callback-based APIs into an interruptible effect and lets registration return cleanup.

```ts
const delay = (ms: number) => Effect.callback<void>((resume) => {
  const id = setTimeout(() => resume(Effect.succeed(undefined)), ms);
  return Effect.sync(() => clearTimeout(id));
});
```

### Changes since 4.0.5

- `catchIf` takes `Refinement<NoInfer<E>, EB>` ([Effect.d.ts:5673](https://unpkg.com/effect@4.1.4/dist/Effect.d.ts#L5673)).
- `ignore` and `ignoreCause` accept `log: "Unhandled"` (4.1.0).
- `fnUntraced` and `fnUntracedEager` accept `({ self }, body)` (4.1.0).
- `race`, `raceFirst`, `raceAll`, `raceAllFirst` and `timeoutOption` no longer drop a loser's result (4.1.3, #10367).
- `try` and `tryPromise` pass an `AbortSignal` only when the thunk declares a parameter (doc change; no release note found).
