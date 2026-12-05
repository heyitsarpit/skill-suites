# `Scope`

Source: [Effect v4 `Scope` API](https://www.effect.website/docs/v4/api/effect/Scope). Examples assume `import { Effect, Exit, Scope } from "effect"`.

`Scope` is a lifetime boundary that owns finalizers and releases resources together when the scope closes.

## API index

1. [Scope.make](#scopemake)
2. [Scope.addFinalizer](#scopeaddfinalizer)
3. [Scope.addFinalizerExit](#scopeaddfinalizerexit)
4. [Scope.close](#scopeclose)
5. [Scope.use](#scopeuse)
6. [Scope.provide](#scopeprovide)
7. [Scope.fork](#scopefork)
8. [Scope](#scope)

### Additional known APIs (not expanded)

`TypeId`, `Closeable`, `State.Empty`, `State.Open`, `State.Closed`, `makeUnsafe`, `forkUnsafe`, `closeUnsafe`

### [Scope.make](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Scope.ts#L251)

Creates a closeable scope that runs registered finalizers sequentially or in parallel.

```ts
const program = Effect.gen(function*() {
  const scope = yield* Scope.make("sequential");
  yield* Scope.close(scope, Exit.void);
});
```

### [Scope.addFinalizer](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Scope.ts#L402)

Registers an effect to run when the scope closes.

```ts
const program = Effect.gen(function*() {
  const scope = yield* Scope.make();
  yield* Scope.addFinalizer(scope, Effect.log("released"));
  yield* Scope.close(scope, Exit.void);
});
```

### [Scope.addFinalizerExit](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Scope.ts#L366)

Registers cleanup that can inspect whether the scope closed successfully or with failure.

```ts
const program = Effect.gen(function*() {
  const scope = yield* Scope.make();
  yield* Scope.addFinalizerExit(scope, (exit) =>
    Effect.log(Exit.isSuccess(exit) ? "ok" : "failed"),
  );
  yield* Scope.close(scope, Exit.void);
});
```

### [Scope.close](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Scope.ts#L520)

Closes a scope and runs all registered finalizers with the supplied `Exit`.

```ts
const program = Effect.gen(function*() {
  const scope = yield* Scope.make();
  yield* Scope.addFinalizer(scope, Effect.log("cleanup"));
  yield* Scope.close(scope, Exit.fail("request failed"));
});
```

### [Scope.use](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Scope.ts#L569)

Runs an effect with a supplied closeable scope and closes that scope when the effect exits.

```ts
const scoped = Effect.gen(function*() {
  const scope = yield* Scope.make();
  return yield* Scope.use(scope)(Effect.succeed("work"));
});
```

The scope also brackets nested acquisitions, so cleanup still runs when the
work fails or is interrupted.

```ts
const request = Effect.gen(function*() {
  const scope = yield* Scope.make();
  return yield* Scope.use(scope)(
    Effect.gen(function*() {
      const connection = yield* Effect.acquireRelease(
        Effect.succeed("connection"),
        () => Effect.log("close connection"),
      );
      yield* Effect.log(`query with ${connection}`);
      return connection;
    }),
  );
});
```

### [Scope.provide](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Scope.ts#L317)

Provides an existing scope to an effect without closing it automatically.

```ts
const scoped = Effect.gen(function*() {
  const scope = yield* Scope.make();
  yield* Scope.provide(scope)(Effect.addFinalizer(Effect.log("cleanup")));
  yield* Scope.close(scope, Exit.void);
});
```

### [Scope.fork](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Scope.ts#L439)

Creates a child scope whose lifetime is attached to its parent.

```ts
const program = Effect.gen(function*() {
  const parent = yield* Scope.make();
  const child = yield* Scope.fork(parent, "sequential");
  yield* Scope.close(parent, Exit.void);
  return child.state._tag;
});
```

Closing the parent also closes an attached child and runs the child's
finalizers.

```ts
const parentOwnsChild = Effect.gen(function*() {
  const parent = yield* Scope.make();
  const child = yield* Scope.fork(parent);
  yield* Scope.addFinalizer(child, Effect.log("child cleanup"));
  yield* Scope.close(parent, Exit.void);
});
```

### [Scope](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Scope.ts#L224)

`Scope` is the service representing a resource lifetime and its finalizer strategy.

```ts
const resource = Effect.gen(function*() {
  const scope = yield* Scope.Scope;
  yield* Scope.addFinalizer(scope, Effect.log("released"));
  return "resource";
});
```
