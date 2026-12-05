# `Cause`

Source: [Effect v4 `Cause` API](https://www.effect.website/docs/v4/api/effect/Cause). Examples assume `import { Cause } from "effect"`.

`Cause` records the structured reasons an Effect computation failed, including typed failures, defects, interruption, and sequential or parallel composition.

## API index

1. [Cause.fail](#causefail)
2. [Cause.die](#causedie)
3. [Cause.interrupt](#causeinterrupt)
4. [Cause.combine](#causecombine)
5. [Cause.map](#causemap)
6. [Cause.findErrorOption](#causefinderroroption)
7. [Cause.findDefect](#causefinddefect)
8. [Cause.hasFails](#causehasfails)
9. [Cause.hasDies](#causehasdies)
10. [Cause.hasInterrupts](#causehasinterrupts)
11. [Cause.squash](#causesquash)
12. [Cause.pretty](#causepretty)
13. [Cause](#cause)
14. [Cause.Reason](#causereason)
15. [Cause.isCause](#causeiscause)
16. [Cause.isReason](#causeisreason)
17. [Cause.empty](#causeempty)
18. [Cause.hasInterruptsOnly](#causehasinterruptsonly)
19. [Cause.findFail](#causefindfail)
20. [Cause.findDie](#causefinddie)
21. [Cause.findInterrupt](#causefindinterrupt)

### Additional known APIs (not expanded)

`TypeId`, `ReasonTypeId`, `Fail`, `Die`, `Interrupt`, `fromReasons`, `makeFailReason`, `makeDieReason`, `makeInterruptReason`, `findError`, `hasInterrupts`, `interruptors`, `filterInterruptors`, `prettyErrors`, `isFailReason`, `isDieReason`, `isInterruptReason`, `annotate`, `reasonAnnotations`, `annotations`, `NoSuchElementError`, `TimeoutError`, `UnknownError`

### [Cause.fail](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L490)

Creates a cause containing one expected, typed failure.

```ts
const cause = Cause.fail({ _tag: "NotFound" as const });
```

### [Cause.die](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L516)

Creates a cause containing an unexpected defect that is not part of the typed error channel.

```ts
const cause = Cause.die(new Error("invariant violated"));
```

### [Cause.interrupt](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L538)

Creates a cause representing interruption by an optional fiber ID.

```ts
const cause = Cause.interrupt(42);
```

### [Cause.combine](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L712)

Combines two structured causes while retaining their individual reasons.

```ts
const combined = Cause.combine(Cause.fail("first"), Cause.fail("second"));
```

### [Cause.map](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L676)

Transforms only typed `Fail` errors; defects and interruptions pass through unchanged.

```ts
const mapped = Cause.map(Cause.fail("bad"), (error) => error.toUpperCase());
```

### [Cause.findErrorOption](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L869)

Extracts the first typed error as an `Option`, discarding the rest of the cause.

```ts
const error = Cause.findErrorOption(Cause.fail("bad"));
```

### [Cause.findDefect](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L952)

Extracts the first defect as a `Result`, preserving the original cause when none exists.

```ts
const defect = Cause.findDefect(Cause.die("bug"));
```

### [Cause.hasFails](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L781)

Checks whether a cause contains at least one typed failure.

```ts
const hasExpectedError = Cause.hasFails(Cause.fail("bad"));
```

### [Cause.hasDies](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L894)

Checks whether a cause contains at least one defect.

```ts
const hasDefect = Cause.hasDies(Cause.die("bug"));
```

### [Cause.hasInterrupts](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L973)

Checks whether a cause contains at least one interruption reason.

```ts
const interrupted = Cause.hasInterrupts(Cause.interrupt(42));
```

### [Cause.squash](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L756)

Collapses a structured cause into the single value used by throwing runners.

```ts
const thrown = Cause.squash(Cause.fail("bad"));
```

### [Cause.pretty](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L1159)

Renders a cause as a human-readable string for logs and diagnostics.

```ts
const message = Cause.pretty(Cause.fail(new Error("request failed")));
```

### [Cause](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L77)

`Cause<E>` is the structured failure value that can preserve typed errors, defects, and interruptions together.

```ts
const cause: Cause.Cause<string> = Cause.fail("invalid");
```

### [Cause.Reason](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L146)

Represents one structured reason: a typed failure, an unexpected defect, or an interruption.

```ts
const reason: Cause.Reason<string> = Cause.fail("invalid").reasons[0];

if (Cause.isFailReason(reason)) {
  console.log(reason.error);
}
```

### [Cause.isCause](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L97)

Checks whether an unknown value is a `Cause` and narrows it to the structured cause type.

```ts
const input: unknown = Cause.die(new Error("bug"));

if (Cause.isCause(input)) {
  console.log(input.reasons.length);
}
```

### [Cause.isReason](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L115)

Checks whether an unknown value is one of the public reason variants carried by a cause.

```ts
const reason: unknown = Cause.interrupt(7).reasons[0];

if (Cause.isReason(reason)) {
  console.log(reason._tag);
}
```

### [Cause.empty](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L464)

Provides the empty cause, which contains no failure, defect, or interruption reasons.

```ts
const cause = Cause.empty;
console.log(cause.reasons.length); // 0
```

### [Cause.hasInterruptsOnly](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L642)

Checks whether every reason in a cause is an interruption and there are no typed failures or defects.

```ts
const interrupted = Cause.interrupt(7);
console.log(Cause.hasInterruptsOnly(interrupted)); // true
console.log(Cause.hasInterruptsOnly(Cause.fail("stop"))); // false
```

### [Cause.findFail](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L811)

Finds the first typed failure and returns the remaining cause as the failure channel when none is found.

```ts
import { Cause, Result } from "effect";

const found = Cause.findFail(Cause.fail("invalid"));
if (Result.isSuccess(found)) {
  console.log(found.success.error);
}
```

### [Cause.findDie](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L923)

Finds the first defect in a cause and preserves the original cause when no defect exists.

```ts
import { Cause, Result } from "effect";

const found = Cause.findDie(Cause.die(new Error("bug")));
if (Result.isSuccess(found)) {
  console.log(found.success.defect);
}
```

### [Cause.findInterrupt](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Cause.ts#L1001)

Finds the first interruption reason in a cause and reports the cause if none is present.

```ts
import { Cause, Result } from "effect";

const found = Cause.findInterrupt(Cause.interrupt(7));
if (Result.isSuccess(found)) {
  console.log(found.success.fiberId);
}
```
