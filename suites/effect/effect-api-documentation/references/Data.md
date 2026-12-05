# `Data`

Source: [Effect v4 `Data` API](https://www.effect.website/docs/v4/api/effect/Data). Examples assume `import { Data } from "effect"`.

`Data` provides immutable data helpers with structural equality, hashing, and tagged or class-based constructors for domain values.

Examples omit `readonly` because `Data` already provides immutable value types.

## API index

1. [Data.Class](#dataclass)
2. [Data.TaggedClass](#datataggedclass)
3. [Data.TaggedEnum](#datataggedenum)
4. [Data.TaggedEnum.WithGenerics](#datataggedenumwithgenerics)
5. [Data.TaggedEnum.Kind](#datataggedenumkind)
6. [Data.TaggedEnum.Args](#datataggedenumargs)
7. [Data.TaggedEnum.Value](#datataggedenumvalue)
8. [Data.TaggedEnum.Constructor](#datataggedenumconstructor)
9. [Data.taggedEnum](#datataggedenum-1)
10. [Data.Error](#dataerror)
11. [Data.TaggedError](#datataggederror)

### Additional known APIs (not expanded)

`TaggedEnum.ConstructorFrom`, `TaggedEnum.GenericMatchers`

### [Data.Class](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Data.ts#L51)

Defines an immutable data class with structural equality and hashing.

```ts
class User extends Data.Class<{ id: string }> {}
const user = new User({ id: "u1" });
```

### [Data.TaggedClass](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Data.ts#L96)

Creates a `Data.Class` variant with a literal `_tag` discriminator.

```ts
class Admin extends Data.TaggedClass("Admin")<{ id: string }> {}
const admin = new Admin({ id: "u1" });
```

### [Data.TaggedEnum](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Data.ts#L149)

Provides the type-level shape for a discriminated union of immutable variants.
Each key becomes the variant's immutable `_tag`; variant records must not define
`_tag` themselves.

```ts
type State = Data.TaggedEnum<{
  Loading: { startedAt: number };
  Ready: { value: string };
}>;
```

### [Data.TaggedEnum.WithGenerics](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Data.ts#L224)

Defines a generic tagged-enum shape. `Count` declares how many type parameters
the shape uses, from one through four, and `this["A"]` through `this["D"]`
stand for those parameters.

```ts
type Box<A> = Data.TaggedEnum<{
  Empty: {};
  Value: { value: A };
}>;

interface BoxDefinition extends Data.TaggedEnum.WithGenerics<1> {
  taggedEnum: Box<this["A"]>;
}
```

### [Data.TaggedEnum.Kind](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Data.ts#L265)

Applies concrete type arguments to a `WithGenerics` definition and produces the
corresponding tagged union type.

```ts
type Box<A> = Data.TaggedEnum<{
  Empty: {};
  Value: { value: A };
}>;

interface BoxDefinition extends Data.TaggedEnum.WithGenerics<1> {
  taggedEnum: Box<this["A"]>;
}

type StringBox = Data.TaggedEnum.Kind<BoxDefinition, string>;
// { _tag: "Empty" } | { _tag: "Value"; value: string }
```

### [Data.TaggedEnum.Args](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Data.ts#L312)

Extracts the constructor fields for one variant, excluding `_tag`. It resolves
to `void` for a variant with no other fields.

```ts
type Result =
  | { _tag: "Ok"; value: number }
  | { _tag: "Err"; error: string };

type OkArgs = Data.TaggedEnum.Args<Result, "Ok">;
// { value: number }
```

### [Data.TaggedEnum.Value](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Data.ts#L346)

Selects the complete variant type, including its `_tag`, from a tagged union.

```ts
type Result =
  | { _tag: "Ok"; value: number }
  | { _tag: "Err"; error: string };

type Ok = Data.TaggedEnum.Value<Result, "Ok">;
// { _tag: "Ok"; value: number }
```

### [Data.TaggedEnum.Constructor](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Data.ts#L398)

Describes the constructor bundle returned by `taggedEnum`. It contains one
constructor per tag, `$is` for tag-based narrowing, and `$match` for exhaustive
matching in data-first or data-last form.

```ts
type Shape =
  | { _tag: "Circle"; radius: number }
  | { _tag: "Rect"; width: number; height: number };

const Shape: Data.TaggedEnum.Constructor<Shape> = Data.taggedEnum<Shape>();

const area = Shape.$match({
  Circle: ({ radius }) => Math.PI * radius ** 2,
  Rect: ({ width, height }) => width * height
});

const value = area(Shape.Circle({ radius: 5 }));
```

### [Data.taggedEnum](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Data.ts#L590)

Generates plain-object constructors and matchers for a `TaggedEnum` definition.
`$is` checks the `_tag` only; use `Schema` to validate untrusted input.

```ts
type Result = Data.TaggedEnum<{
  Ok: { value: number };
  Err: { error: string };
}>;

const Result = Data.taggedEnum<Result>();
const result = Result.Ok({ value: 42 });

const message = Result.$match(result, {
  Ok: ({ value }) => `ok: ${value}`,
  Err: ({ error }) => `error: ${error}`
});
```

### [Data.Error](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Data.ts#L723)

Creates a yieldable error class with structural data behavior.

```ts
class DecodeError extends Data.Error<{ input: string }> {}
const error = new DecodeError({ input: "?" });
```

### [Data.TaggedError](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Data.ts#L770)

Creates a yieldable error class with a stable `_tag` for tag-based recovery.

```ts
class NotFound extends Data.TaggedError("NotFound")<{ id: string }> {}
const error = new NotFound({ id: "u1" });
```
