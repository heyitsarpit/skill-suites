# `Brand`

Source: [Effect v4 `Brand` API](https://www.effect.website/docs/v4/api/effect/Brand). Recipe: [branded types](https://github.com/Effect-TS/website/blob/6ee985b191a6e9135fb9853853f300b25ea587ad/apps/web/src/content/docs/v4/code-style/branded-types.mdx#L190). Examples use `Brand` from `effect`.

`Brand` adds nominal meaning to structural TypeScript values without changing their runtime representation, helping keep distinct domain identifiers from being mixed.

## API index

1. [Brand.make](#brandmake)
2. [Brand.nominal](#brandnominal)
3. [Brand.all](#brandall)
4. [Brand.Constructor.is](#brandconstructoris)
5. [Brand.Constructor.option](#brandconstructoroption)
6. [Brand.Constructor.result](#brandconstructorresult)
7. [Brand.Branded](#brandbranded)
8. [Brand.FromConstructor](#brandfromconstructor)
9. [Brand.Unbranded](#brandunbranded)

### Additional known APIs (not expanded)

`Brand`, `Constructor`, `BrandError`, `check`, `Brand.Keys`, `Brand.Brands`, `Brand.EnsureCommonBase`

### [Brand.make](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Brand.ts#L249)

Creates a branded constructor that validates inputs at runtime while preserving a distinct compile-time type.

```ts
import { Brand } from "effect"

type UserId = Brand.Branded<string, "UserId">
const UserId = Brand.make<UserId>((value) => value.length > 0)
const id = UserId("user-1")
```

### [Brand.nominal](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Brand.ts#L228)

Creates a zero-runtime-check constructor for identifiers that need type separation rather than validation.

```ts
import { Brand } from "effect"

type OrderId = Brand.Branded<string, "OrderId">
const OrderId = Brand.nominal<OrderId>()
const id = OrderId("order-1")
```

### [Brand.all](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Brand.ts#L308)

Combines multiple brand checks so a value must satisfy every domain invariant.

```ts
import { Brand } from "effect"

type Int = Brand.Branded<number, "Int">
type Positive = Brand.Branded<number, "Positive">
const Int = Brand.make<Int>(Number.isInteger)
const Positive = Brand.make<Positive>((value) => value > 0)
const PositiveInt = Brand.all(Int, Positive)
```

### [Brand.Constructor.is](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Brand.ts#L80)

Checks a value without throwing and narrows it to the branded type when valid.

```ts
import { Brand } from "effect"

type UserId = Brand.Branded<string, "UserId">
const UserId = Brand.make<UserId>((value) => value.length > 0)
const raw: string = "user-1"
if (UserId.is(raw)) {
  const id: UserId = raw
}
```

### [Brand.Constructor.option](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Brand.ts#L69)

Returns `Some` for a valid branded value and `None` for invalid input.

```ts
import { Brand } from "effect"

type Port = Brand.Branded<number, "Port">
const Port = Brand.make<Port>((value) => value >= 1 && value <= 65535)
const maybePort = Port.option(8080)
```

### [Brand.Constructor.result](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Brand.ts#L75)

Returns a typed `Result` that preserves the `BrandError` when validation fails.

```ts
import { Brand } from "effect"

type Port = Brand.Branded<number, "Port">
const Port = Brand.make<Port>((value) => value >= 1 && value <= 65535)
const checked = Port.result(0)
```

### [Brand.Branded](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Brand.ts#L211)

Adds a compile-time brand to an existing base type without changing its runtime representation.

```ts
import { Brand } from "effect"

type UserId = Brand.Branded<string, "UserId">
declare const id: UserId
const raw: string = id
```

### [Brand.FromConstructor](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Brand.ts#L159)

Extracts the branded value type produced by a constructor.

```ts
import { Brand } from "effect"

const UserId = Brand.nominal<Brand.Branded<string, "UserId">>()
type UserId = Brand.FromConstructor<typeof UserId>
```

### [Brand.Unbranded](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Brand.ts#L167)

Recovers the underlying base type when an API needs to accept either a branded value or its raw input.

```ts
import { Brand } from "effect"

type UserId = Brand.Branded<string, "UserId">
type UserIdInput = Brand.Unbranded<UserId>
const input: UserIdInput = "user-1"
```
