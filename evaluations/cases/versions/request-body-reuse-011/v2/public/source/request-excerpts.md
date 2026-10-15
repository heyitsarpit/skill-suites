# Hono source excerpts

Exact excerpts from pinned Hono `src/request.ts`, version 4.13.13, revision
`588ec13fa68ea44fed1b5e1b503341db2bf09d70`. Copyright (c) 2021-present, Yusuke Wada and Hono
contributors. MIT license; see `LICENSE.txt`. Ellipses mark omitted source lines.

## `src/request.ts:67`

```ts
  bodyCache: BodyCache = {}
```

## `src/request.ts:217-244`

```ts
  #cachedBody = (key: keyof Body) => {
    const { bodyCache, raw } = this
    const cachedBody = bodyCache[key]

    if (cachedBody) {
      return cachedBody
    }

    for (const anyCachedKey in bodyCache) {
      return (bodyCache[anyCachedKey as keyof Body] as Promise<BodyInit>).then((body) => {
        if (anyCachedKey === 'json') {
          body = JSON.stringify(body)
        }
        // Rebuilding the body through a bare `Response` loses the request's media
        // type, so a representation that needs it (e.g. `formData()`) can no longer
        // be produced even though the bytes are still available. Carry the original
        // `Content-Type` over, except for `FormData`, where `Response` must generate
        // a fresh multipart boundary of its own.
        const contentType =
          anyCachedKey === 'formData' ? undefined : raw.headers.get('content-type')
        return new Response(body, {
          headers: contentType ? { 'Content-Type': contentType } : undefined,
        })[key]()
      })
    }

    return (bodyCache[key] = raw[key]())
  }
```

## `src/request.ts:258-260`

```ts
  json<T = any>(): Promise<T> {
    return this.#cachedBody('text').then((text: string) => JSON.parse(text))
  }
```

## `src/request.ts:274-276`

```ts
  text(): Promise<string> {
    return this.#cachedBody('text')
  }
```
