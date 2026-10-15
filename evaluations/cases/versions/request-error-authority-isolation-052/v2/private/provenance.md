# Source and fixture provenance

Hono source: `https://github.com/honojs/hono`, version 4.13.13, commit
`588ec13fa68ea44fed1b5e1b503341db2bf09d70`. The source excerpts are byte-faithful selections from
`compose.ts`, `context.ts`, and `hono-base.ts`; full-file hashes and excerpt hash are in
`private/source-pins.json`. The exact MIT license is retained at `public/hono/LICENSE`.

`service.ts` and the two test files are case-local fixtures, not upstream Hono code or claims about a
production application. The service imports the actual pinned `hono` package; no fake framework or
mock error owner is provided. The full 37-file import closure is intentionally excluded. A future
runtime harness may provide the pinned package externally, but no install or execution occurred here.
