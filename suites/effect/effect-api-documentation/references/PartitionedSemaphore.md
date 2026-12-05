# `PartitionedSemaphore`

Source: [Effect v4 `PartitionedSemaphore` API](https://www.effect.website/docs/v4/api/effect/PartitionedSemaphore). Examples assume `import { Effect, PartitionedSemaphore } from "effect"`.

`PartitionedSemaphore` limits concurrent work with independent permit budgets selected by partition key.

## API index

1. [PartitionedSemaphore.PartitionedSemaphore](#partitionedsemaphorepartitionedsemaphore)
2. [PartitionedSemaphore.make](#partitionedsemaphoremake)
3. [PartitionedSemaphore.withPermits](#partitionedsemaphorewithpermits)
4. [PartitionedSemaphore.withPermit](#partitionedsemaphorewithpermit)
5. [PartitionedSemaphore.withPermitsIfAvailable](#partitionedsemaphorewithpermitsifavailable)
6. [PartitionedSemaphore.available](#partitionedsemaphoreavailable)
7. [PartitionedSemaphore.capacity](#partitionedsemaphorecapacity)
8. [PartitionedSemaphore.take](#partitionedsemaphoretake)
9. [PartitionedSemaphore.release](#partitionedsemaphorerelease)

### Additional known APIs (not expanded)

`PartitionedTypeId`, `makeUnsafe`, `Partitioned`

### [PartitionedSemaphore.PartitionedSemaphore](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/PartitionedSemaphore.ts#L62)

Represents a permit pool that tracks waiting and acquired work by partition key.

```ts
const limits: PartitionedSemaphore.PartitionedSemaphore<string> = yield* PartitionedSemaphore.make({ permits: 4 });
```

### [PartitionedSemaphore.make](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/PartitionedSemaphore.ts#L115)

Creates a partitioned semaphore with a shared total permit count.

```ts
const limits = yield* PartitionedSemaphore.make({ permits: 4 });
```

### [PartitionedSemaphore.withPermits](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/PartitionedSemaphore.ts#L462)

Runs an effect after acquiring weighted permits for a partition and releases them on exit.

```ts
const result = yield* PartitionedSemaphore.withPermits(limits, "tenant-a", 2, Effect.succeed("work"));
```

### [PartitionedSemaphore.withPermit](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/PartitionedSemaphore.ts#L506)

Runs an effect while holding one permit for a partition.

```ts
const result = yield* PartitionedSemaphore.withPermit(limits, "tenant-a", Effect.succeed("work"));
```

### [PartitionedSemaphore.withPermitsIfAvailable](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/PartitionedSemaphore.ts#L544)

Runs partitioned work only when permits are immediately available, returning an `Option` otherwise.

```ts
const result = yield* PartitionedSemaphore.withPermitsIfAvailable(limits, 1, Effect.succeed("work"));
```

### [PartitionedSemaphore.available](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/PartitionedSemaphore.ts#L353)

Reads the number of currently available permits.

```ts
const free = yield* PartitionedSemaphore.available(limits);
```

### [PartitionedSemaphore.capacity](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/PartitionedSemaphore.ts#L372)

Reads the fixed total permit capacity.

```ts
const total = PartitionedSemaphore.capacity(limits);
```

### [PartitionedSemaphore.take](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/PartitionedSemaphore.ts#L401)

Acquires permits for a partition with explicit release control.

```ts
yield* PartitionedSemaphore.take(limits, "tenant-a", 2);
```

### [PartitionedSemaphore.release](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/PartitionedSemaphore.ts#L428)

Returns manually acquired permits to the shared pool.

```ts
yield* PartitionedSemaphore.release(limits, 2);
```
