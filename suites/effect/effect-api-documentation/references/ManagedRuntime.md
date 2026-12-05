# `ManagedRuntime`

Source: [Effect v4 `ManagedRuntime` API](https://www.effect.website/docs/v4/api/effect/ManagedRuntime). Examples assume `import { Context, Effect, Layer, ManagedRuntime } from "effect"`. A `ManagedRuntime` is the owner of the layer-built context and its resource scope: create one at an application or test boundary, reuse it for runs, and dispose it at that boundary's end.

## API index

1. [ManagedRuntime.make](#managedruntimemake)
2. [ManagedRuntime.runPromise](#managedruntimerunpromise)
3. [ManagedRuntime.runFork](#managedruntimerunfork)
4. [ManagedRuntime.runPromiseExit](#managedruntimerunpromiseexit)
5. [ManagedRuntime.runSync](#managedruntimerunsync)
6. [ManagedRuntime.dispose](#managedruntimedispose)
7. [ManagedRuntime.context](#managedruntimecontext)
8. [ManagedRuntime.disposeEffect](#managedruntimedisposeeffect)
9. [ManagedRuntime](#managedruntime)

### Additional known APIs (not expanded)

`TypeId`, `isManagedRuntime`, `ManagedRuntime.Services`, `ManagedRuntime.Error`, `ManagedRuntime.runSyncExit`, `ManagedRuntime.runCallback`, `ManagedRuntime.memoMap`, `ManagedRuntime.contextEffect`

### [ManagedRuntime.make](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/ManagedRuntime.ts#L273)

Builds a reusable runtime from a layer and owns that layer's resources until disposal. Layer construction is lazy, so the first run or `context()` call performs the build.

```ts
class Counter extends Context.Service<Counter, {
  readonly next: () => Effect.Effect<number>
}>()("Counter") {}

const counterLayer = Layer.effect(
  Counter,
  Effect.acquireRelease(
    Effect.sync(() => {
      let value = 0
      return { next: () => Effect.sync(() => ++value) }
    }),
    () => Effect.log("counter closed"),
  ),
)
const runtime = ManagedRuntime.make(counterLayer)
const first = await runtime.runPromise(Effect.flatMap(Counter, (counter) => counter.next()))
await runtime.dispose()
```

### [ManagedRuntime.runPromise](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/ManagedRuntime.ts#L185)

Runs an effect against the runtime's cached services and rejects its promise on failure.

```ts
const Port = Context.Service<number>("Port");
const runtime = ManagedRuntime.make(Layer.succeed(Port, 8080));
const port = await runtime.runPromise(Effect.service(Port));
```

### [ManagedRuntime.runFork](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/ManagedRuntime.ts#L132)

Starts an effect in the managed runtime and returns its fiber.

```ts
const runtime = ManagedRuntime.make(Layer.empty);
const fiber = runtime.runFork(Effect.succeed("started"));
```

### [ManagedRuntime.runPromiseExit](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/ManagedRuntime.ts#L196)

Runs an effect and resolves with its `Exit` instead of rejecting on failure.

```ts
const runtime = ManagedRuntime.make(Layer.empty);
const exit = runtime.runPromiseExit(Effect.fail("bad input"));
```

### [ManagedRuntime.runSync](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/ManagedRuntime.ts#L155)

Runs a synchronous effect against the managed runtime and returns its value.

```ts
const runtime = ManagedRuntime.make(Layer.empty);
const value = runtime.runSync(Effect.succeed(42));
```

### [ManagedRuntime.dispose](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/ManagedRuntime.ts#L208)

Releases the runtime's layer resources from Promise-based host code. Disposal closes the runtime-owned scope; the same runtime must not be used for later runs.

```ts
const runtime = ManagedRuntime.make(Layer.empty);
await runtime.dispose();
```

### [ManagedRuntime.context](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/ManagedRuntime.ts#L116)

Materializes the runtime's service context, building the layer lazily on first access.

```ts
const runtime = ManagedRuntime.make(Layer.empty);
const services = await runtime.context();
```

### [ManagedRuntime.disposeEffect](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/ManagedRuntime.ts#L217)

Provides disposal as an `Effect` for workflows that already run inside Effect.

```ts
const runtime = ManagedRuntime.make(Layer.empty);
const program = Effect.ensuring(Effect.succeed("work"), runtime.disposeEffect);
```

### [ManagedRuntime](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/ManagedRuntime.ts#L112)

Represents a reusable runtime whose layer-built context and resource scope are cached together.

```ts
const runtime: ManagedRuntime.ManagedRuntime<never, never> = ManagedRuntime.make(Layer.empty);
```
