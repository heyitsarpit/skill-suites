# `Schema`

Source: [Effect v4 `Schema` API](https://www.effect.website/docs/v4/api/effect/Schema). Examples assume `import { Schema } from "effect"`.

`Schema` defines runtime-checked data contracts for decoding unknown input, encoding output, validating values, and deriving TypeScript types.

## API index

1. [Schema.Schema](#schemaschema)
2. [Schema.Type](#schematype)
3. [Schema.Codec.Encoded](#schemacodecencoded)
4. [Schema.Codec.DecodingServices](#schemacodecdecodingservices)
5. [Schema.Codec.EncodingServices](#schemacodecencodingservices)
6. [Schema.toType](#schematotype)
7. [Schema.toEncoded](#schematoencoded)
8. [Schema.TaggedStruct](#schemataggedstruct)
9. [Schema.Opaque](#schemaopaque)
10. [Schema.Struct](#schemastruct)
11. [Schema.decodeUnknownEffect](#schemadecodeunknowneffect)
12. [Schema.decodeUnknownSync](#schemadecodeunknownsync)
13. [Schema.encodeEffect](#schemaencodeeffect)
14. [Schema.String](#schemastring)
15. [Schema.Number](#schemanumber)
16. [Schema.Literal](#schemaliteral)
17. [Schema.Union](#schemaunion)
18. [Schema.TaggedUnion](#schemataggedunion)
19. [Schema.Array](#schemaarray)
20. [Schema.Record](#schemarecord)
21. [Schema.Tuple](#schematuple)
22. [Schema.optional](#schemaoptional)
23. [Schema.brand](#schemabrand)
24. [Schema.DateFromString](#schemadatefromstring)
25. [Schema.OptionFromOptionalNullOr](#schemaoptionfromoptionalnullor)
26. [Schema.makeFilter](#schemamakefilter)
27. [Schema.Struct.mapFields](#schemastructmapfields)
28. [Schema.withDecodingDefaultKey](#schemawithdecodingdefaultkey)
29. [Schema.withConstructorDefault](#schemawithconstructordefault)
30. [Schema.fromJsonString](#schemafromjsonstring)
31. [Schema.toCodecJson](#schematocodecjson)

### Additional known APIs (not expanded)

`Constraint`, `Top`, `Codec`, `Decoder`, `Encoder`, `SchemaError`, `declareConstructor`, `declare`, `revealBottom`, `annotate`, `annotateEncoded`, `annotateKey`, `revealCodec`, `toStandardSchemaV1`, `toStandardJSONSchemaV1`, `is`, `asserts`, `decodeEffect`, `decodeExit`, `decodeUnknownExit`, `decodeOption`, `decodeUnknownOption`, `decodeResult`, `decodeUnknownResult`, `decodePromise`, `decodeUnknownPromise`, `decodeSync`, `encodeUnknownEffect`, `encodeUnknownExit`, `encodeExit`, `encodeOption`, `encodeUnknownOption`, `encodeResult`, `encodeUnknownResult`, `encodePromise`, `encodeUnknownPromise`, `encodeUnknownSync`, `encodeSync`, `make`, `asClass`, `isSchema`, `optionalKey`, `requiredKey`, `required`, `mutableKey`, `readonlyKey`, `toType`, `toEncoded`, `flip`, `TemplateLiteral`, `Enum`, `Literals`, `Unknown`, `Never`, `Null`, `Undefined`, `Boolean`, `BigInt`, `Array`, `NonEmptyArray`, `ArrayEnsure`, `TupleWithRest`, `TaggedStruct`, `toTaggedUnion`, `Date`, `DateFromMillis`, `DateValid`, `NumberFromString`, `StringFromBase64`, `StringFromHex`, `URL`, `Duration`, `DateTimeUtc`, `DateTimeZoned`, `isAscii`, `Rational`, `RationalFromString`, `DurationFromIsoString`, `DateTimeUtcFromHttpDate`, `RetryAfter`, `RetryAfterFromString`, `SemVer`, `SemVerFromString`, `SemVerRange`, `SemVerRangeFromString`, `toCodecGoJson`

## Encoding and decoding practices

These practices were checked against lint-bomb's pinned Effect 4.0.5 source.
The [getting-started recipe](https://github.com/Effect-TS/website/blob/6ee985b191a6e9135fb9853853f300b25ea587ad/apps/web/src/content/docs/v4/schema/getting-started.mdx)
and [transformations recipe](https://github.com/Effect-TS/website/blob/6ee985b191a6e9135fb9853853f300b25ea587ad/apps/web/src/content/docs/v4/schema/transformations.mdx)
provide examples. Installed declarations remain the authority when reference versions disagree.

- Declare each codec once. Derive only the parsers consumers need and reuse them at boundaries.
  Add wrappers only for behavior such as domain error translation.
- Preserve inferred codec types. `Schema.Schema<T>` retains only the type-side view;
  use `Schema.Codec<T, E, RD, RE>` when an annotation must preserve both directions and services.
- Decode `unknown` with `decodeUnknownEffect`; use `decodeEffect` for typed encoded input.
  Encode typed domain values with `encodeEffect`. Typed variants still validate at runtime.
- Keep transformations in the schema. Encoding validates and runs the reverse transformation;
  it can fail. Decoding and encoding have separate service requirements.
- Use existing schema-aware HTTP and storage integrations before adding manual parsing layers.

### Execution and failure policy

| Need | Parser family |
| --- | --- |
| Effect composition, asynchronous work, or required services | Effect |
| Synchronous validation with failure details as data | Result |
| Synchronous success/absence without validation details | Option |
| Promise-based host boundary | Promise |
| Synchronous boundary where invalid input should throw | Sync |

Exit adapters retain the full outcome. Synchronous adapters cannot successfully run async work.
Result and Option adapters handle schema mismatches.
Defects and other failure causes can still throw.
Schema Effect adapters use `SchemaError`; lower-level SchemaParser adapters expose `SchemaIssue.Issue`.
Preserve structured issues until presentation or meaningful domain error translation.

### Construction and boundary policies

Constructors `.make` and `.makeEffect` consume constructor input and apply type-side validation.
They do not replace encoded-input decoding. `.make` throws; `.makeEffect` exposes `SchemaIssue.Issue`.
Constructor defaults do not establish decoding defaults. `toType` discards the encoding path;
use it to validate decoded representations without replaying wire transformations.

Choose excess-property policy explicitly: default parsing strips unknown keys; `"error"` rejects them.
Choose `errors: "all"` when callers need multiple available issues. Keep checks enabled for admission.

Test both supported directions. Domain round trips should preserve the codec's intended equivalence.
Wire round trips may normalize defaults, absence, formatting, or other representations.
Do not require byte-identical JSON unless the protocol explicitly guarantees it.
Preserve distinct omission and null meanings before converting them into a shared `None`.

### [Schema.Schema](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L825)

Describes a typed value together with decoding, encoding, and validation behavior.

```ts
const UserId: Schema.Schema<string> = Schema.String;
```

### [Schema.Type](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L792)

Extracts a schema's decoded `Type`; the schema also exposes that type through its `Type` field. The [Schema getting-started recipe](https://github.com/Effect-TS/website/blob/6ee985b191a6e9135fb9853853f300b25ea587ad/apps/web/src/content/docs/v4/schema/getting-started.mdx) shows both forms.

```ts
const Person = Schema.Struct({ name: Schema.String, age: Schema.Number });
type PersonType = Schema.Schema.Type<typeof Person>;
type PersonTypeDirect = typeof Person.Type;
```

### [Schema.Codec.Encoded](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L852)

Extracts a schema's encoded representation, which can differ from its decoded `Type`.

```ts
const NumberFromString = Schema.NumberFromString;
type Encoded = Schema.Codec.Encoded<typeof NumberFromString>; // string
type EncodedDirect = typeof NumberFromString.Encoded; // string
```

### [Schema.Codec.DecodingServices](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L870)

Extracts the services required while decoding a schema. Decoding and encoding requirements are tracked separately; the [Schema transformations recipe](https://github.com/Effect-TS/website/blob/6ee985b191a6e9135fb9853853f300b25ea587ad/apps/web/src/content/docs/v4/schema/transformations.mdx) demonstrates direction-specific requirements.

```ts
const Person = Schema.Struct({ name: Schema.String });
type DecodingServices = Schema.Codec.DecodingServices<typeof Person>; // never
type DecodingServicesDirect = typeof Person.DecodingServices; // never
```

### [Schema.Codec.EncodingServices](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L888)

Extracts the services required while encoding a schema.

```ts
const Person = Schema.Struct({ name: Schema.String });
type EncodingServices = Schema.Codec.EncodingServices<typeof Person>; // never
type EncodingServicesDirect = typeof Person.EncodingServices; // never
```

### [Schema.toType](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L2514)

Creates a type-side schema view that sets `Encoded` to the decoded `Type` and discards the encoding transformation path.

```ts
const TypeView = Schema.toType(Schema.NumberFromString);
type Type = typeof TypeView.Type; // number
type Encoded = typeof TypeView.Encoded; // number
```

### [Schema.toEncoded](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L2556)

Creates an encoded-side schema view that sets `Type` to the original `Encoded` type and discards the decoding transformation path.

```ts
const EncodedView = Schema.toEncoded(Schema.NumberFromString);
type Type = typeof EncodedView.Type; // string
type Encoded = typeof EncodedView.Encoded; // string
```

### [Schema.TaggedStruct](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L6070)

Creates a struct schema with a literal `_tag`; `make` fills the tag, while decoding and encoding require it in the input.

```ts
const User = Schema.TaggedStruct("User", { name: Schema.String });
const constructed = User.make({ name: "Ada" });
const decoded = Schema.decodeUnknownSync(User)({ _tag: "User", name: "Ada" });
```

### [Schema.Opaque](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L6324)

Wraps a schema so its decoded `Type` is a nominal `Self` type while retaining the base schema's encoded and service views.

```ts
class Person extends Schema.Opaque<Person>()(Schema.Struct({ name: Schema.String })) {}
const person = Schema.decodeUnknownSync(Person)({ name: "Alice" });
type PersonType = Schema.Schema.Type<typeof Person>; // Person
```

### [Schema.Struct](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L3452)

Builds an object schema from named field schemas and derives its decoded type.

```ts
const User = Schema.Struct({ id: Schema.String, age: Schema.Number });
const user = Schema.decodeUnknownSync(User)({ id: "u1", age: 30 });
```

### [Schema.decodeUnknownEffect](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L1368)

Decodes unknown input into an `Effect` that fails with `SchemaError` when validation fails.

```ts
import { Effect, Schema } from "effect";

const decode = Schema.decodeUnknownEffect(Schema.Number);
const program = decode("42").pipe(Effect.catchTag("SchemaError", () => Effect.succeed(0)));
```

Decode at an external boundary, then keep the rest of the workflow typed instead
of passing `unknown` into domain logic.

```ts
const Request = Schema.Struct({
  userId: Schema.String.pipe(Schema.brand("UserId")),
  limit: Schema.NumberFromString,
});

const decodeRequest = Schema.decodeUnknownEffect(Request);

const handle = (input: unknown) =>
  decodeRequest(input).pipe(
    Effect.map(({ userId, limit }) => `load ${limit} items for ${userId}`),
  );
```

### [Schema.decodeUnknownSync](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L1767)

Decodes unknown input synchronously and throws when the schema rejects it.

```ts
const value = Schema.decodeUnknownSync(Schema.Number)(42);
```

### [Schema.encodeEffect](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L1868)

Encodes a value already typed by the schema into an `Effect` result.

```ts
import { Effect, Schema } from "effect";

const program = Schema.encodeEffect(Schema.NumberFromString)(42);
Effect.runPromise(program).then(console.log);
```

### [Schema.String](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L3017)

Validates string values and supplies the string type to combinators.

```ts
const value = Schema.decodeUnknownSync(Schema.String)("hello");
```

### [Schema.Number](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L3041)

Validates number values.

```ts
const value = Schema.decodeUnknownSync(Schema.Number)(42);
```

### [Schema.Literal](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L2656)

Accepts exactly one literal value and narrows the decoded type to that literal.

```ts
const Ok = Schema.Literal("ok");
const value = Schema.decodeUnknownSync(Ok)("ok");
```

### [Schema.Union](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L4804)

Accepts input matching any member schema.

```ts
const Id = Schema.Union([Schema.String, Schema.Number]);
const value = Schema.decodeUnknownSync(Id)("user-1");
```

### [Schema.TaggedUnion](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L6259)

Builds a discriminated union from cases and adds tag-based guards and matching.

```ts
const Event = Schema.TaggedUnion({
  Created: { id: Schema.String },
  Deleted: { id: Schema.String },
});
const event = Schema.decodeUnknownSync(Event)({ _tag: "Created", id: "u1" });
```

The same tagged schema can validate an incoming event and dispatch each case to
an effectful handler.

```ts
const handleEvent = (input: unknown) =>
  Schema.decodeUnknownEffect(Event)(input).pipe(
    Effect.flatMap(
      Event.match({
        Created: ({ id }) => Effect.log(`index ${id}`),
        Deleted: ({ id }) => Effect.log(`remove ${id}`),
      }),
    ),
  );
```

### [Schema.Array](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L4534)

Builds a readonly array schema from an element schema.

```ts
const Tags = Schema.Array(Schema.String);
const tags = Schema.decodeUnknownSync(Tags)(["api", "v4"]);
```

### [Schema.Record](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L3829)

Builds a record schema with validated dynamic keys and values.

```ts
const Scores = Schema.Record(Schema.String, Schema.Number);
const scores = Schema.decodeUnknownSync(Scores)({ alice: 10 });
```

### [Schema.Tuple](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L4291)

Builds a fixed-length tuple schema with per-position schemas.

```ts
const Entry = Schema.Tuple([Schema.String, Schema.Number]);
const entry = Schema.decodeUnknownSync(Entry)(["attempts", 3]);
```

### [Schema.optional](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L2386)

Allows a struct field to be absent or explicitly `undefined`.

```ts
const User = Schema.Struct({ name: Schema.String, nickname: Schema.optional(Schema.String) });
const user = Schema.decodeUnknownSync(User)({ name: "Ada" });
```

### [Schema.brand](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L5120)

Adds a nominal TypeScript brand to an existing schema without changing runtime checks.

```ts
const UserId = Schema.String.pipe(Schema.brand("UserId"));
const id = Schema.decodeUnknownSync(UserId)("u1");
```

### [Schema.DateFromString](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L10532)

Decodes string-encoded dates into JavaScript `Date` values.

```ts
const date = Schema.decodeUnknownSync(Schema.DateFromString)("2024-01-01");
```

### [Schema.OptionFromOptionalNullOr](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L8786)

Transforms an optional, nullable field into a required `Option` field. Available since
v4.0.0; verified against installed `effect@4.0.0-rc.112`.

```ts
const User = Schema.Struct({ nickname: Schema.OptionFromOptionalNullOr(Schema.String) });
const decodeUser = Schema.decodeResult(User);
type UserInput = typeof User.Encoded;
type User = typeof User.Type;
```

`UserInput` permits an omitted nickname, `null`, `undefined`, or a string. Decoding maps
the first three cases to `Option.none()` and valid strings to `Option.some(value)`.
`User.nickname` is required and has type `Option<string>`; invalid present values still
fail the inner schema. Decoding applies any inner schema transformation before wrapping
its output in `Some`.

Encoding maps `Some` through the inner schema and encodes `None` according to the optional
second argument, `{ onNoneEncoding: "omit" | null | undefined }`. The default is `"omit"`,
which removes the key; the other choices emit an explicit `null` or `undefined`.

```ts
const UserWire = Schema.Struct({
  nickname: Schema.OptionFromOptionalNullOr(Schema.String, { onNoneEncoding: null }),
});
```

Use this transformation at the schema boundary when these absence forms have the same
domain meaning. If omission and explicit null mean different operations, model that
distinction before normalizing them into one `None` case.

### [Schema.makeFilter](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L6448)

Creates a custom check over decoded data. Return `true` for success or `{ path, issue }`
to attach a relational failure to a field. An array of issues reports multiple failures;
an empty array succeeds. Strings and SchemaIssue values are also supported failures.

```ts
const Window = Schema.Struct({ start: Schema.Int, end: Schema.Int }).check(
  Schema.makeFilter(({ start, end }) =>
    start <= end || { path: ["end"], issue: "Must follow start" }),
);
```

Decoding with `{ errors: "all" }` collects available failures. The optional third argument,
`abort: true`, stops subsequent checks when this filter fails. Choose accumulation or ordered
failure deliberately; neither replaces algorithm-specific admission phases.

### [Schema.Struct.mapFields](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L3395)

Derives a struct by transforming its field definitions. Selected fields retain their own
schemas, but parent-level checks are dropped by default. Rebuild relational checks that the
new schema needs; `unsafePreserveChecks: true` requires proving they remain valid.

```ts
import { Struct } from "effect";
const UserFields = Schema.Struct({ id: Schema.String, name: Schema.NonEmptyString });
const UserIdentity = UserFields.mapFields(Struct.pick(["id"]));
```

Use `Schema.toType` instead when you need the decoded representation of the whole schema,
including required Option fields, without replaying its input transformations.

### [Schema.withDecodingDefaultKey](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L5772)

Provides an encoded default for a missing struct key during decoding. The decoded field
is required. Present `undefined` does not activate this default, and malformed present
values still fail. The default passes through the field's decoding transformation.

```ts
import { Effect } from "effect";
const RetryInput = Schema.Struct({
  attempts: Schema.Int.pipe(Schema.withDecodingDefaultKey(Effect.succeed(3))),
});
```

The optional `encodingStrategy` is `"passthrough"` by default; `"omit"` omits the field
when encoding. Choose a default only when omission has that concrete domain meaning;
represent meaningful absence with Option instead.

### [Schema.withConstructorDefault](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Schema.ts#L5695)

Provides a default to the schema's constructor. It does not make missing encoded input
valid during decoding. This example permits `RetryConstruction.make({})`, while its decoder
still requires `attempts`.

```ts
import { Effect } from "effect";
const RetryConstruction = Schema.Struct({
  attempts: Schema.Int.pipe(Schema.withConstructorDefault(Effect.succeed(3))),
});
```

### [Schema.fromJsonString](https://unpkg.com/effect@4.0.5/src/Schema.ts#L9828)

```ts
function fromJsonString<S extends Schema.Constraint>(
  schema: S,
  options?: {
    readonly reviver?: Parameters<typeof JSON.parse>[1] | undefined;
    readonly replacer?: SchemaGetter.JsonReplacer | undefined;
    readonly space?: Parameters<typeof JSON.stringify>[2] | undefined;
  },
): Schema.fromJsonString<S>;
```

Decodes JSON text, then decodes the parsed value with the supplied schema.
Encoding first encodes the domain value, then stringifies the encoded representation.
Syntax errors and payload mismatches remain in the parser's schema failure channel.
This wrapper does not itself derive JSON representations for arbitrary domain types.

```ts
const Request = Schema.Struct({ id: Schema.NonEmptyString });
const RequestFromJson = Schema.fromJsonString(Request);
const decode = Schema.decodeEffect(RequestFromJson);
const encode = Schema.encodeEffect(RequestFromJson);

const request = decode('{"id":"r1"}'); // Effect<{ readonly id: string }, SchemaError>
const json = encode({ id: "r1" });     // Effect<string, SchemaError>
```

Keep the codec private if consumers only need its parser functions.
Omit the encoder when the module only reads JSON; omit the decoder when it only writes JSON.

### [Schema.toCodecJson](https://unpkg.com/effect@4.0.5/src/Schema.ts#L17103)

```ts
const toCodecJson: <S extends Schema.Constraint>(schema: S) => Schema.toCodecJson<S>;
```

Derives a codec with `Json` as its encoded form and the original schema's decoded type.
Derivation follows serialization annotations.
It preserves explicit encodings and service requirements.
Derivation builds a codec; the chosen parser executes transformations and handles failure.
Custom declarations without serialization annotations fall back to a Json encoded schema.
That fallback does not invent conversions; non-JSON declaration values may still fail.

```ts
const BigIntFromJson = Schema.fromJsonString(Schema.toCodecJson(Schema.BigInt));
const decode = Schema.decodeEffect(BigIntFromJson);
const encode = Schema.encodeEffect(BigIntFromJson);

const json = encode(123n);        // succeeds with JSON text '"123"'
const value = decode('"123"');    // succeeds with 123n
```

Use `toCodecJson` for canonical JSON-compatible values; add `fromJsonString` for JSON text.
Do not add canonical derivation when an existing explicit wire codec already defines the protocol.

### Changes since 4.0.5

- Breaking: `TaggedUnion.match`/`matchOrElse` infer their output; explicit output type arguments are gone (4.1.0, #10061).
- Breaking: `isAnyOf` accepts only tag values of its members (4.1.3, #10355).
- Breaking: `toEquivalence` and `toFormatter` derive from the decoded side (4.1.3, #10453).
- Struct fields named after `Object.prototype` members need an own property (4.1.3, #9612).
- `Enum` takes `const A`; `toIso` types nested class fields (4.1.3, #10348).
