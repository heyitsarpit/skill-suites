# `Request`

Source: [Effect v4 `Request` API](https://www.effect.website/docs/v4/api/effect/Request). Examples assume `import { Effect, Request } from "effect"`.

`Request` is a typed data value describing one lookup or operation that can execute directly or be handled by a `RequestResolver`.

## API index

1. [Request.tagged](#requesttagged)
2. [Request.Class](#requestclass)
3. [Request.TaggedClass](#requesttaggedclass)
4. [Request.completeEffect](#requestcompleteeffect)
5. [Request.succeed](#requestsucceed)
6. [Request.fail](#requestfail)
7. [Request.of](#requestof)
8. [Request.isRequest](#requestisrequest)

### Additional known APIs (not expanded)

`Request`, `Any`, `Error`, `Success`, `Services`, `Result`, `Constructor`, `complete`, `failCause`, `makeEntry`, `Entry`

### [Request.tagged](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Request.ts#L327)

Creates a typed request constructor that adds a stable `_tag`, making mixed request unions easy to dispatch in a resolver.

```ts
interface GetUser extends Request.Request<string, Error> {
  readonly _tag: "GetUser";
  readonly id: string;
}
const GetUser = Request.tagged<GetUser>("GetUser");
const request = GetUser({ id: "user-1" });
```

### [Request.Class](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Request.ts#L363)

Creates a class base for request values. Subclasses call `super` with their data fields, which keeps class-based domain requests compatible with the resolver protocol without adding a tag automatically.

```ts
class GetUser extends Request.Class<{ id: number }, string, Error> {
  constructor(readonly id: number) {
    super({ id })
  }
}

const request = new GetUser(123)
```

### [Request.TaggedClass](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Request.ts#L401)

Defines a class-based request with a fixed tag and typed fields for domain models that benefit from constructors and tagged unions.

```ts
class GetUserById extends Request.TaggedClass("GetUserById")<
  { id: string },
  string,
  Error
> {}
const request = new GetUserById({ id: "user-1" });
```

### [Request.completeEffect](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Request.ts#L462)

Completes a resolver entry from an effect, translating its success or typed failure into the request result.

```ts
interface GetUser extends Request.Request<string, Error> {
  readonly id: string;
}
declare const entry: Request.Entry<Request.Request<string, Error>>;
const completeUser = Request.completeEffect(entry, Effect.succeed("Ada"));
```

### [Request.succeed](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Request.ts#L539)

Completes a pending request entry with its successful value.

```ts
declare const entry: Request.Entry<Request.Request<string, Error>>;
const completeUser = Request.succeed(entry, "Ada");
```

### [Request.fail](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Request.ts#L490)

Completes a pending request entry with its typed request error.

```ts
declare const entry: Request.Entry<Request.Request<string, Error>>;
const failUser = Request.fail(entry, new Error("user not found"));
```

### [Request.of](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Request.ts#L282)

Creates a constructor for an untagged request type when the request shape itself is the useful identity.

```ts
interface GetSettings extends Request.Request<Readonly<Record<string, string>>, Error> {
  readonly accountId: string;
}
const GetSettings = Request.of<GetSettings>();
const request = GetSettings({ accountId: "acct-1" });
```

### [Request.isRequest](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Request.ts#L251)

Checks and narrows unknown input before passing it to request-aware infrastructure.

```ts
declare const candidate: unknown;
if (Request.isRequest(candidate)) {
  const request = candidate;
}
```
