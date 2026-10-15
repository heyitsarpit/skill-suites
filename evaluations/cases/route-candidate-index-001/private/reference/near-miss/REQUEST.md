# Prepare route matching for repeated requests

Design a route matcher that registers routes once and handles many requests.
Each request scans registrations, checks methods, reclassifies patterns, splits wildcards,
and tokenizes named segments. Reduce repeated route-derived work across varied paths.
Preserve the behavior below. Choose any representation; no incident or measured speedup is supplied.

Return one proposed Technical Spec as a code-adjacent `.spec`, plus `spec.index`.
Use the supported Workflow artifact format. The `workflow` CLI is available on PATH.
Run `workflow index`, `workflow check`, and `workflow format --check` in your output root.
Use `workflow format --write` there if needed. Structural readiness requires both read-only
checks to pass and the index to resolve the proposed Spec. Quality is judged separately.
Do not implement, run experiments or benchmarks, install dependencies, or produce a Plan or Tasks.
Specify shapes, caller usage, ownership, lifetime, boundaries,
invariants, failure assumptions, registration-to-result flow, tradeoffs, and costs.
Include planned evidence.
Distinguish proposed checks from executed proof. This packet is the complete input.

## Input and output

External values:

```ts
type Registration = { method: string; pattern: string; handler: string };
type Request = { method: string; path: string };
type Match = { handler: string; params: Readonly<Record<string, string>> };
```

Build receives ordered valid registrations and publishes an immutable snapshot.
Requests use that snapshot until discarded.
No updates, hot reload, partial builds, or concurrent publication protocols are required.
Prevent aliasing mutable caller inputs. Handler strings are opaque; identical registrations remain
distinct entries even with equal handlers. Match returns all matching entries in order,
each with its own parameters. No match returns an empty list. Match never executes handlers.

Methods are nonempty uppercase ASCII strings. A registration matches an equal request method,
or any request method when its method is `ALL`. There is no implicit HEAD fallback.

## Retained pattern language

- Static absolute paths: `/`, or slash-separated nonempty literal segments.
- Absolute paths with ordinary named segments such as `/items/:id/details/:section`.
  Literal segments contain ASCII letters, digits, `_`, or `-`. Names contain ASCII letters,
  digits, or `_`, including reserved object names. Each named segment occupies a whole segment.
- Global wildcards `*` and `/*`.
- A static non-root path followed by `/*`, such as `/assets/*`.

Except for `/` and wildcard suffixes, patterns have no trailing slash or empty segments.
Optional parameters, custom regex, middle wildcards, bare prefix stars (`/assets*`), and mixed
named/wildcard patterns are excluded. All inputs are valid; invalid registrations need no handling.

Request paths are absolute, case-sensitive strings made of `/` and the same literal characters.
Empty segments and trailing slashes may occur in requests. No decoding, slash collapsing,
query strings, fragments, or URL normalization occurs.

## Matching contract

Static patterns match exact text or that text plus exactly one trailing `/`.
Thus `/book` matches `/book` and `/book/`, but not `/Book` or `/book//`.
The same rule means `/` matches `/` and `//`, but not `///`.

Named segments capture one nonempty segment without `/`. All literal segments must match
exactly. After the complete pattern, at most one trailing slash is accepted. For example,
`/u/:id/posts` matches `/u/42/posts/`, but rejects `/u//posts` and `/u/42/posts//`.
The first occurrence of a repeated name wins: `/:id/:id` on `/123/456` yields `id: "123"`.
Captures belong to each matching registration.
Overlapping handlers cannot share incompatible values.
`constructor` and `__proto__` are ordinary own keys; parameter lookup has no inherited keys.
Entries without named segments have empty parameters.

Both global wildcards match every admitted request path, including `/` and `//`.
A terminal slash wildcard matches its static base or any text beginning with base plus `/`.
`/assets/*` matches `/assets`, `/assets/`, `/assets/a/b`, and `/assets//`, but not `/assets-v2`.

Every matching registration is returned in original order. There is no most-specific winner,
deduplication, or grouping of ALL results before other methods.

## Examples

Register these entries in the displayed order:

```text
GET *                    outer
ALL /posts/get           common
GET /:id/:action         generic
GET /posts/:id           post
GET /posts/:id           post
POST /posts/:id          write
GET /*                   inner
```

For `GET /posts/get`, return:

```text
outer   {}
common  {}
generic { id: "posts", action: "get" }
post    { id: "get" }
post    { id: "get" }
inner   {}
```

For `POST /posts/get`, return `common {}` then `write { id: "get" }`.
For `DELETE /unrelated`, return nothing. Separately, an empty table returns nothing for every
request; a table containing only `GET /book` returns nothing for `POST /book` or `GET /missing`.

## Workload and decision evidence

Consider synthetic tables of 10, 100, and 1,000 registrations and 100,000 requests per snapshot.
Mix static, named, global and terminal wildcards, ALL, misses, wrong methods, and overlapping
matches. Use many distinct concrete paths, including varied parameter values. A complete-response
memo alone does not meet the goal of reducing repeated route-derived work across varied paths.
No universal speedup or numerical latency target is required.

Explain removed and added work: construction, retained memory, and requests.
Include unavoidable work proportional to returned entries.
Compare a viable alternative and conditions with little benefit. Propose observable correctness
and cost checks, inputs, comparison basis, and refuting or inconclusive outcomes.
Keep checks proportional to a proposal; runtime proof remains future work.
