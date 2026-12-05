# `Ref`

Source: [Effect v4 `Ref` API](https://www.effect.website/docs/v4/api/effect/Ref). Examples assume `import { Ref } from "effect"` and an enclosing `Effect.gen`.

`Ref` is an effect-safe mutable cell for atomic reads and updates of shared state.

## API index

1. [Ref.Ref](#refref)
2. [Ref.make](#refmake)
3. [Ref.get](#refget)
4. [Ref.set](#refset)
5. [Ref.update](#refupdate)
6. [Ref.modify](#refmodify)
7. [Ref.getAndSet](#refgetandset)
8. [Ref.updateAndGet](#refupdateandget)
9. [Ref.getAndUpdate](#refgetandupdate)

### Additional known APIs (not expanded)

`makeUnsafe`, `getAndUpdateSome`, `setAndGet`, `modifySome`, `updateSome`, `updateSomeAndGet`, `getUnsafe`

### [Ref.Ref](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Ref.ts#L65)

Represents mutable state whose reads and updates compose as `Effect` values.

```ts
const counter: Ref.Ref<number> = yield* Ref.make(0);
```

### [Ref.make](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Ref.ts#L186)

Creates a `Ref` initialized with a value.

```ts
const counter = yield* Ref.make(0);
```

### [Ref.get](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Ref.ts#L212)

Reads the current value without changing it.

```ts
const count = yield* Ref.get(counter);
```

### [Ref.set](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Ref.ts#L248)

Replaces the current value.

```ts
yield* Ref.set(counter, 10);
```

### [Ref.update](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Ref.ts#L612)

Updates the value with a pure function.

```ts
yield* Ref.update(counter, (count) => count + 1);
```

### [Ref.modify](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Ref.ts#L490)

Atomically derives a new state and a separate result from the old state.

```ts
const previous = yield* Ref.modify(counter, (count) => [count, count + 1]);
```

### [Ref.getAndSet](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Ref.ts#L283)

Sets a value and returns the previous value.

```ts
const previous = yield* Ref.getAndSet(counter, 0);
```

### [Ref.updateAndGet](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Ref.ts#L651)

Updates a value and returns the new value.

```ts
const next = yield* Ref.updateAndGet(counter, (count) => count + 1);
```

### [Ref.getAndUpdate](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Ref.ts#L323)

Updates a value and returns the previous value.

```ts
const previous = yield* Ref.getAndUpdate(counter, (count) => count + 1);
```
