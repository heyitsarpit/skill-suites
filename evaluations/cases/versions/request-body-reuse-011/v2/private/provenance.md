# Source and adaptation record

Source: Hono, https://github.com/honojs/hono
Revision: 588ec13fa68ea44fed1b5e1b503341db2bf09d70; version 4.13.13.
Pinned upstream file: `src/request.ts`; see `source-pins.json` for its hash.
The public cross-section is exact source from lines 67, 217-244, 258-260 and 274-276.
The public MIT license and attribution accompany the excerpts; the private license copy is retained.

Static source inspection only. The excerpt shows a `bodyCache` field on each `HonoRequest`.
`#cachedBody` returns an existing same-key promise, caches a direct `raw[key]()` call, and can
derive a different representation through `Response` from another cached result. That derived
promise is not assigned under the new key. `.json()` parses cached text for each call; `.text()`
returns the cached text promise. These facts describe the excerpt, not the evaluation adaptation.

The public workload, byte sizes, operation charges, memory accounting and target budgets are
synthetic model assumptions, not Hono measurements. The one-shot stream, pre-created legal copies,
three consumers, identity key, held acquisition, failure types, terminal disposal, fixtures and
approval boundary are explicit adaptations. The proposal does not claim Hono violates them or
that an upstream defect was observed. Source tests were not run; no candidate or product execution
or measurement is included.
