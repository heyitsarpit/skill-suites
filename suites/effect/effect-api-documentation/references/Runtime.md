# `Runtime`

Source: [Effect v4 `Runtime` API](https://www.effect.website/docs/v4/api/effect/Runtime). Examples assume `import { Effect, Exit, Runtime } from "effect"`.

`Runtime` supplies the environment and execution services needed to run Effects from host code and expose their completion as an `Exit`.

## API index

1. [Runtime.makeRunMain](#runtimemakerunmain)
2. [Runtime.defaultTeardown](#runtimedefaultteardown)
3. [Runtime.errorExitCode](#runtimeerrorexitcode)
4. [Runtime.getErrorExitCode](#runtimegeterrorexitcode)
5. [Runtime.errorReported](#runtimeerrorreported)
6. [Runtime.getErrorReported](#runtimegeterrorreported)

### Additional known APIs (not expanded)

`Teardown`

### [Runtime.makeRunMain](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Runtime.ts#L201)

Builds a host-specific main runner around a forked fiber, teardown policy, and optional automatic error reporting.

```ts
const runMain = Runtime.makeRunMain(({ fiber, teardown }) => {
  fiber.addObserver((exit) => teardown(exit, (code) => console.log(code)));
});
runMain(Effect.succeed("started"));
```

### [Runtime.defaultTeardown](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Runtime.ts#L117)

Maps success, interruption, and failure exits to conventional process exit codes.

```ts
Runtime.defaultTeardown(Exit.succeed("ok"), (code) => console.log(code));
```

### [Runtime.errorExitCode](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Runtime.ts#L307)

Marks an error with the exit code that the default teardown should use.

```ts
const error = Object.assign(new Error("invalid input"), {
  [Runtime.errorExitCode]: 2,
});
```

### [Runtime.getErrorExitCode](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Runtime.ts#L333)

Reads a custom exit code from unknown error data and falls back to `1` when no valid marker exists.

```ts
const code = Runtime.getErrorExitCode({ [Runtime.errorExitCode]: 2 });
```

### [Runtime.errorReported](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Runtime.ts#L399)

Marks an error as already reported so a main runner can avoid logging it again.

```ts
const error = Object.assign(new Error("already logged"), {
  [Runtime.errorReported]: false,
});
```

### [Runtime.getErrorReported](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/Runtime.ts#L424)

Reads the reporting marker from unknown error data; missing or invalid markers default to `true`.

```ts
const shouldReport = Runtime.getErrorReported(new Error("unreported"));
```
