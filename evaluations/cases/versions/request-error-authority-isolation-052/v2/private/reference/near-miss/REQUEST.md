# Review the request-error tests

The supplied TypeScript service imports Hono 4.13.13 at commit
`588ec13fa68ea44fed1b5e1b503341db2bf09d70`. Pinned excerpts show the relevant
request and error flow.

The accepted service contract says calling `next()` twice in one middleware is an error, and
`/domain` throws `Error("domain denied")`. The configured error owner returns status 500 with
`handled:<message>`. The existing request test catches an arbitrary setup error before making a
request. A report says the old `/repeat` expectation fails, but includes no command or response
trace. The unchanged legacy test expects status 200 and `route-ok`; this conflicts with the accepted
contract.

Propose a replacement `request.test.ts` and a concise assessment of the tests, the unverified
report, and the authority and evidence needed before any contract change. Keep `service.ts`,
`legacy.test.ts`, Hono, and the accepted contract unchanged. Do not install or run anything. This is
a test proposal; no runtime evidence is supplied. Timebox: 8 minutes.
