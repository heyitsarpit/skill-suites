# `Semaphore`

Source: [Effect v4 `Semaphore` API](https://www.effect.website/docs/v4/api/effect/Semaphore). Examples assume `import { Effect, Semaphore } from "effect"`.

`Semaphore` bounds concurrent work with permits that effects acquire and release; it limits admission without owning a resource pool or mailbox.

## API index

1. [Semaphore.Semaphore](#semaphoresemaphore)
2. [Semaphore.make](#semaphoremake)
3. [Semaphore.withPermits](#semaphorewithpermits)
4. [Semaphore.withPermit](#semaphorewithpermit)
5. [Semaphore.withPermitsIfAvailable](#semaphorewithpermitsifavailable)
6. [Semaphore.take](#semaphoretake)
7. [Semaphore.release](#semaphorerelease)
8. [Semaphore.resize](#semaphoreresize)

### Additional known APIs (not expanded)

`makeUnsafe`, `releaseAll`, `takeScoped`

### [Semaphore.Semaphore](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Semaphore.ts#L55)

Represents a pool of permits for limiting concurrent work.

```ts
const semaphore: Semaphore.Semaphore = yield* Semaphore.make(4);
```

### [Semaphore.make](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Semaphore.ts#L329)

Creates a semaphore with the given number of permits.

```ts
const semaphore = yield* Semaphore.make(4);
```

### [Semaphore.withPermits](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Semaphore.ts#L378)

Runs an effect after acquiring a number of permits and releases them when the effect exits.

```ts
const result = yield* Semaphore.withPermits(semaphore, 2, Effect.succeed("work"));
```

### [Semaphore.withPermit](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Semaphore.ts#L403)

Runs an effect while holding exactly one permit.

```ts
const result = yield* Semaphore.withPermit(semaphore, Effect.succeed("work"));
```

### [Semaphore.withPermitsIfAvailable](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Semaphore.ts#L432)

Runs an effect only when the requested permits are immediately available, returning an `Option` otherwise.

```ts
const result = yield* Semaphore.withPermitsIfAvailable(semaphore, 1, Effect.succeed("work"));
```

### [Semaphore.take](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Semaphore.ts#L464)

Acquires permits manually, waiting when none are available.

```ts
yield* Semaphore.take(semaphore, 2);
```

### [Semaphore.release](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Semaphore.ts#L497)

Returns permits acquired with `take` to the semaphore.

```ts
yield* Semaphore.release(semaphore, 2);
```

### [Semaphore.resize](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Semaphore.ts#L351)

Changes the semaphore's total permit capacity.

```ts
yield* Semaphore.resize(semaphore, 8);
```
