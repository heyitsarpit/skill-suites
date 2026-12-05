# `FiberHandle`

Source: [Effect v4 `FiberHandle` API](https://www.effect.website/docs/v4/api/effect/FiberHandle). Examples assume `import { Effect, FiberHandle } from "effect"`.

`FiberHandle` owns one replaceable background fiber, providing a focused boundary for starting, joining, interrupting, and observing that work.

## API index

1. [FiberHandle.FiberHandle](#fiberhandlefiberhandle)
2. [FiberHandle.make](#fiberhandlemake)
3. [FiberHandle.run](#fiberhandlerun)
4. [FiberHandle.get](#fiberhandleget)
5. [FiberHandle.set](#fiberhandleset)
6. [FiberHandle.clear](#fiberhandleclear)
7. [FiberHandle.awaitEmpty](#fiberhandleawaitempty)
8. [FiberHandle.join](#fiberhandlejoin)
9. [FiberHandle.runtime](#fiberhandleruntime)

### Additional known APIs (not expanded)

`isFiberHandle`, `makeRuntime`, `makeRuntimePromise`, `setUnsafe`, `getUnsafe`, `runtimePromise`

### [FiberHandle.FiberHandle](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/FiberHandle.ts#L55)

Represents a scoped slot for one managed fiber; starting a new fiber interrupts the previous one by default.

```ts
const current: FiberHandle.FiberHandle<string, Error> = yield* FiberHandle.make();
```

### [FiberHandle.make](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/FiberHandle.ts#L138)

Creates a scoped handle whose current fiber is interrupted when the scope closes.

```ts
const program = Effect.scoped(Effect.gen(function*() {
  const handle = yield* FiberHandle.make();
  return yield* FiberHandle.get(handle);
}));
```

### [FiberHandle.run](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/FiberHandle.ts#L556)

Forks an effect into the handle, replacing the current fiber unless `onlyIfMissing` is set.

```ts
const fiber = yield* FiberHandle.run(handle, refresh);
```

### [FiberHandle.get](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/FiberHandle.ts#L468)

Reads the current fiber as an `Option` inside `Effect`.

```ts
const current = yield* FiberHandle.get(handle);
```

### [FiberHandle.set](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/FiberHandle.ts#L377)

Stores an already-forked fiber in the handle and interrupts the previous one by default.

```ts
yield* FiberHandle.set(handle, Effect.runFork(refresh));
```

### [FiberHandle.clear](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/FiberHandle.ts#L499)

Interrupts the current fiber, if any, and leaves the handle empty.

```ts
yield* FiberHandle.clear(handle);
```

### [FiberHandle.awaitEmpty](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/FiberHandle.ts#L809)

Waits for the current fiber to complete without propagating its failure as the handle’s join signal.

```ts
yield* FiberHandle.awaitEmpty(handle);
```

### [FiberHandle.join](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/FiberHandle.ts#L782)

Waits for the managed fiber to fail or for the handle to close.

```ts
yield* FiberHandle.join(handle);
```

### [FiberHandle.runtime](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/FiberHandle.ts#L641)

Captures the current environment and returns a direct runner for replacing the handle’s fiber.

```ts
const runFork = yield* FiberHandle.runtime(handle)<AppServices>();
runFork(App.refresh);
```
