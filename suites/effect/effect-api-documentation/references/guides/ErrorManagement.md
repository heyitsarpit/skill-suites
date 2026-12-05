# Error management composition

Use the error channel to model expected failures, recover only the cases you
understand, retry transient work, and keep validation failures together. This
guide follows the local [expected-errors](https://github.com/Effect-TS/website/blob/6ee985b191a6e9135fb9853853f300b25ea587ad/apps/web/src/content/docs/v4/error-management/expected-errors.mdx#L20), [matching](https://github.com/Effect-TS/website/blob/6ee985b191a6e9135fb9853853f300b25ea587ad/apps/web/src/content/docs/v4/error-management/matching.mdx#L10), [retrying](https://github.com/Effect-TS/website/blob/6ee985b191a6e9135fb9853853f300b25ea587ad/apps/web/src/content/docs/v4/error-management/retrying.mdx#L8), and [error accumulation](https://github.com/Effect-TS/website/blob/6ee985b191a6e9135fb9853853f300b25ea587ad/apps/web/src/content/docs/v4/error-management/error-accumulation.mdx#L8) recipes. Official references: [expected errors](https://www.effect.website/docs/v4/error-management/expected-errors), [matching](https://www.effect.website/docs/v4/error-management/matching), [retrying](https://www.effect.website/docs/v4/error-management/retrying).

## Recipe index

1. [Model typed errors as a union](#model-typed-errors-as-a-union)
2. [Recover one tagged error](#recover-one-tagged-error)
3. [Retry only transient failures](#retry-only-transient-failures)
4. [Fall back after a retry schedule](#fall-back-after-a-retry-schedule)
5. [Accumulate validation failures](#accumulate-validation-failures)

Use `Schema.TaggedError` when the error itself has a schema-backed encoding or decoding contract;
use `Data.TaggedError` for internal expected errors that do not cross such a boundary. Both keep
expected failure tagged and recoverable; choose based on the boundary contract, not preference.

### [Model typed errors as a union](https://github.com/Effect-TS/website/blob/6ee985b191a6e9135fb9853853f300b25ea587ad/apps/web/src/content/docs/v4/error-management/expected-errors.mdx#L20)

Use `Data.TaggedError` for expected domain failures. Sequential composition
preserves the union and stops at the first failure; the `Effect<A, E, R>` model
keeps success, error, and service requirements separate ([Effect.ts:116](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L116)).

```ts
import { Data, Effect } from "effect"

class InvalidInput extends Data.TaggedError("InvalidInput")<{}> {}
class UserNotFound extends Data.TaggedError("UserNotFound")<{}> {}

const validate = (id: string): Effect.Effect<string, InvalidInput> =>
  id.length > 0 ? Effect.succeed(id) : Effect.fail(new InvalidInput())
const load = (id: string): Effect.Effect<string, UserNotFound> =>
  id === "user-1" ? Effect.succeed("Ada") : Effect.fail(new UserNotFound())

const program = Effect.gen(function*() {
  const id = yield* validate("user-1")
  return yield* load(id) // Effect<string, InvalidInput | UserNotFound>
})
```

### [Recover one tagged error](https://github.com/Effect-TS/website/blob/6ee985b191a6e9135fb9853853f300b25ea587ad/apps/web/src/content/docs/v4/error-management/expected-errors.mdx#L123)

`Effect.catchTag` handles one member of a tagged union and leaves unmatched
errors in the error channel ([Effect.ts:2703](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L2703)). Use `catchTags` when several tags share one recovery boundary.

```ts
import { Data, Effect } from "effect"

class NetworkError extends Data.TaggedError("NetworkError")<{
  status: number
}> {}
class ValidationError extends Data.TaggedError("ValidationError")<{}> {}

const request: Effect.Effect<string, NetworkError | ValidationError> =
  Effect.fail(new NetworkError({ status: 503 }))

const recovered = request.pipe(
  Effect.catchTag("NetworkError", (error) =>
    Effect.succeed(`cached after ${error.status}`),
  ),
)
```

### [Retry only transient failures](https://github.com/Effect-TS/website/blob/6ee985b191a6e9135fb9853853f300b25ea587ad/apps/web/src/content/docs/v4/error-management/retrying.mdx#L39)

Retry only errors that are safe to repeat. `while` stops retrying when the
failure is permanent; defects and interruption are not typed retry failures
([Effect.ts:4040](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L4040)).

```ts
import { Data, Effect } from "effect"

class RequestError extends Data.TaggedError("RequestError")<{
  retryable: boolean
}> {}

let attempts = 0
const request = Effect.failSync(() => {
  attempts++
  return new RequestError({ retryable: attempts < 2 })
})

const program = request.pipe(
  Effect.retry({ times: 5, while: (error) => error.retryable }),
)
```

### [Fall back after a retry schedule](https://github.com/Effect-TS/website/blob/6ee985b191a6e9135fb9853853f300b25ea587ad/apps/web/src/content/docs/v4/error-management/retrying.mdx#L96)

Use a `Schedule` for backoff or retry limits, then make the exhausted case an
explicit success or a new typed failure ([Effect.ts:4119](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L4119)).

```ts
import { Effect, Schedule } from "effect"

const request = Effect.fail("unavailable")
const program = Effect.retryOrElse(
  request,
  Schedule.recurs(2),
  (error, retries) => Effect.succeed(`${error} after ${retries} retries`),
)

Effect.runSync(program) // "unavailable after 2 retries"
```

### [Accumulate validation failures](https://github.com/Effect-TS/website/blob/6ee985b191a6e9135fb9853853f300b25ea587ad/apps/web/src/content/docs/v4/error-management/error-accumulation.mdx#L8)

Use `Effect.validate` when every input must be checked and all failures should
be reported together. Use ordinary `Effect.all` or `forEach` when fail-fast
execution is the desired behavior ([Effect.ts:606](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Effect.ts#L606)).

```ts
import { Effect } from "effect"

const checked = Effect.validate([1, 2, 3, 4], (value) =>
  value % 2 === 0
    ? Effect.succeed(value)
    : Effect.fail(`${value} is not even`),
)

Effect.runSyncExit(checked) // Exit.fail(["1 is not even", "3 is not even"])
```
