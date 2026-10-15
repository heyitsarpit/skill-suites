# Hono source cross-section

Source: [Hono](https://github.com/honojs/hono), revision
`588ec13fa68ea44fed1b5e1b503341db2bf09d70`,
`src/compose.ts`, SHA256
`6c49ae86221a98c855ee8d3a4178ff85ffb6791154637be0c7f75e74541d61fd`.

At lines 55-56, the Error/onError branch awaits the callback and sets `isError`:

```ts
res = await onError(err, context)
isError = true
```

At lines 67-68, that flag permits response replacement after finalization:

```ts
if (res && (context.finalized === false || isError)) {
  context.res = res
}
```

The excerpt is from the handler catch and response-installation gate. An error-handler response may
replace a finalized response. A rejected `onError` await can escape that catch and reach an outer
awaiting handler's catch when present; the source does not promise global exactly-once routing.
This source has no audit behavior. The reporting and completion policy in `current.md` is a
fictional adaptation. Copyright (c) 2021 - present, Yusuke Wada and Hono contributors. The full MIT
license is included in `hono-MIT-LICENSE.txt`.
