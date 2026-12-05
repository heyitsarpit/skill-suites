# `Latch`

Source: [installed Effect rc.112 `Latch` source](https://unpkg.com/effect@4.1.4/src/Latch.ts). Examples assume `import { Effect, Fiber, Latch } from "effect"`.

`Latch` is a reusable fiber gate: it can open for current and future waiters, release only current waiters, and close to suspend later work again.

## API index

1. [Latch.make](#latchmake)
2. [Latch.await](#latchawait)
3. [Latch.open](#latchopen)
4. [Latch.release](#latchrelease)
5. [Latch.close](#latchclose)
6. [Latch.whenOpen](#latchwhenopen)

### Additional known APIs (not expanded)

`Latch`, `makeUnsafe`, `openUnsafe`, `closeUnsafe`

### [Latch.make](https://unpkg.com/effect@4.1.4/src/Latch.ts#L164)

Creates a latch inside `Effect`. It starts closed unless `true` is passed.

```ts
const latch = yield* Latch.make(false);
```

### [Latch.await](https://unpkg.com/effect@4.1.4/src/Latch.ts#L266)

Suspends until the latch is open or the current waiters are released. An open latch completes immediately.

```ts
const waiter = latch.await.pipe(Effect.as("ready"));
```

### [Latch.open](https://unpkg.com/effect@4.1.4/src/Latch.ts#L198)

Opens the latch and releases current and future waiters. The result is `true` only when the state changed.

```ts
yield* Latch.open(latch);
```

### [Latch.release](https://unpkg.com/effect@4.1.4/src/Latch.ts#L241)

Releases the current waiters without opening the latch; later waiters still suspend.

```ts
yield* Latch.release(latch);
```

### [Latch.close](https://unpkg.com/effect@4.1.4/src/Latch.ts#L293)

Closes an open latch so future `await` calls suspend again.

```ts
yield* Latch.close(latch);
```

### [Latch.whenOpen](https://unpkg.com/effect@4.1.4/src/Latch.ts#L338)

Gates another effect behind the latch while preserving that effect's success, failure, and requirements.

```ts
const workAfterReady = Latch.whenOpen(latch, Effect.succeed("started"));
```
