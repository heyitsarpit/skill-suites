# `NodeRuntime`

Source: [Effect v4 Node runtime guide](https://www.effect.website/docs/v4/platform/runtime). Examples assume `import { Effect } from "effect"` and `import { NodeRuntime } from "@effect/platform-node"`.

`NodeRuntime` adapts an Effect program to Node.js process startup, signal handling, execution, and shutdown.

## API index

1. [NodeRuntime.runMain](#noderuntimerunmain)

### Additional known APIs (not expanded)

`NodeRuntime`

### [NodeRuntime.runMain](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/platform-node/src/NodeRuntime.ts#L39)

Runs an Effect as a Node.js process entrypoint with interruption for `SIGINT`/`SIGTERM`, failure reporting, exit codes, and final teardown.

```ts
const program = Effect.succeed("server started");
NodeRuntime.runMain(program, { disableErrorReporting: true });
```
