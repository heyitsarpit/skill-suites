# `HttpRouter` (unstable)

Import from `effect/unstable/http`. This module registers typed routes and
middleware, decodes request data, and turns an application layer into an HTTP
handler.

Source: [Effect v4 `HttpRouter` API](https://www.effect.website/docs/v4/api/effect/unstable/http/HttpRouter).

## API index

1. [HttpRouter.HttpRouter](#httprouterhttprouter)
2. [HttpRouter.make](#httproutermake)
3. [HttpRouter.add](#httprouteradd)
4. [HttpRouter.addAll](#httprouteraddall)
5. [HttpRouter.route](#httprouterroute)
6. [HttpRouter.schemaJson](#httprouterschemajson)
7. [HttpRouter.schemaNoBody](#httprouterschemanobody)
8. [HttpRouter.schemaParams](#httprouterschemaparams)
9. [HttpRouter.params](#httprouterparams)
10. [HttpRouter.middleware](#httproutermiddleware)
11. [HttpRouter.cors](#httproutercors)
12. [HttpRouter.prefixPath](#httprouterprefixpath)
13. [HttpRouter.toHttpEffect](#httproutertohttpeffect)
14. [HttpRouter.serve](#httprouterserve)
15. [HttpRouter.toWebHandler](#httproutertowebhandler)

### Additional known APIs (not expanded)

`HttpRouter.RouteContext`, `HttpRouter.RouterConfig`, `HttpRouter.PathInput`, `HttpRouter.schemaPathParams`, `HttpRouter.prefixRoute`, `HttpRouter.use`, `HttpRouter.layer`, `HttpRouter.provideRequest`, `HttpRouter.disableLogger`, `HttpRouter.addGlobalMiddleware`

### [HttpRouter.HttpRouter](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/unstable/http/HttpRouter.ts#L47)

The router service stores routes, global middleware, and the effect that dispatches the current request.

```ts
import { HttpRouter } from "effect/unstable/http"

const router = HttpRouter.HttpRouter
```

### [HttpRouter.make](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/unstable/http/HttpRouter.ts#L118)

Constructs an empty router that can later be provided to route and middleware layers.

```ts
import { HttpRouter } from "effect/unstable/http"

const router = HttpRouter.make
```

### [HttpRouter.add](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/unstable/http/HttpRouter.ts#L486)

Creates a layer registering one route with a static response, response effect, or request-aware handler.

```ts
import { Effect } from "effect"
import { HttpRouter, HttpServerResponse } from "effect/unstable/http"

const health = HttpRouter.add(
  "GET",
  "/health",
  Effect.succeed(HttpServerResponse.text("ok")),
)
```

### [HttpRouter.addAll](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/unstable/http/HttpRouter.ts#L520)

Registers a collection of routes together and can apply one path prefix to all of them.

```ts
const routes = HttpRouter.addAll([
  HttpRouter.route("GET", "/health", Effect.succeed(HttpServerResponse.text("ok"))),
], { prefix: "/v1" })
```

### [HttpRouter.route](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/unstable/http/HttpRouter.ts#L652)

Builds a reusable `Route` value before registering it with `addAll` or another router.

```ts
const healthRoute = HttpRouter.route(
  "GET",
  "/health",
  Effect.succeed(HttpServerResponse.text("ok")),
)
```

### [HttpRouter.schemaJson](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/unstable/http/HttpRouter.ts#L305)

Decodes request metadata and a JSON body with a `Schema`, failing on invalid JSON or schema input.

```ts
import { Schema } from "effect"

const input = HttpRouter.schemaJson(Schema.Struct({ body: Schema.String }))
```

### [HttpRouter.schemaNoBody](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/unstable/http/HttpRouter.ts#L360)

Decodes method, URL, headers, cookies, path parameters, and search parameters without reading the body.

```ts
import { Schema } from "effect"

const request = HttpRouter.schemaNoBody(Schema.Struct({ method: Schema.String }))
```

### [HttpRouter.schemaParams](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/unstable/http/HttpRouter.ts#L411)

Decodes path and search parameters together, with path values taking precedence when keys overlap.

```ts
import { Schema } from "effect"

const params = HttpRouter.schemaParams(Schema.Struct({ id: Schema.String }))
```

### [HttpRouter.params](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/unstable/http/HttpRouter.ts#L287)

Reads the captured path parameters for the current matched route.

```ts
const id = Effect.map(HttpRouter.params, (params) => params.id)
```

### [HttpRouter.middleware](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/unstable/http/HttpRouter.ts#L919)

Creates typed route middleware that can provide request services or handle route errors.

```ts
const withRequestId = HttpRouter.middleware((effect) => effect)
```

### [HttpRouter.cors](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/unstable/http/HttpRouter.ts#L1153)

Adds global CORS middleware with explicit origins, methods, headers, and credentials policy.

```ts
const cors = HttpRouter.cors({
  allowedOrigins: ["https://app.example.com"],
  credentials: true,
})
```

### [HttpRouter.prefixPath](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/unstable/http/HttpRouter.ts#L699)

Combines a route path with a prefix while handling root and wildcard paths consistently.

```ts
const path = HttpRouter.prefixPath("/users", "/v1")
```

### [HttpRouter.toHttpEffect](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/unstable/http/HttpRouter.ts#L563)

Builds the request-handling effect from an application layer, preserving router and request dependencies.

```ts
const handler = HttpRouter.toHttpEffect(health)
```

### [HttpRouter.serve](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/unstable/http/HttpRouter.ts#L1219)

Runs an application layer through an HTTP server, with optional server-wide middleware and router configuration.

```ts
const server = HttpRouter.serve(health)
```

### [HttpRouter.toWebHandler](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/unstable/http/HttpRouter.ts#L1283)

Builds a Fetch-compatible handler and disposal function for serverless, worker, and test environments.

```ts
const web = HttpRouter.toWebHandler(health)
const response = await web.handler(new Request("https://example.com/health"))
```
