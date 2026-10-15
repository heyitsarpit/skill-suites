Choose and write one module integration regression test for the supplied production p-limit
public default export. Protect its concurrency-one reservation through settlement and release after
rejection. The real queue dependency must run; independently authored job fixtures may provide
controlled promises, but must not replace the limiter or its queue. No private exports or sleeps.

Return a runnable `rejection.test.mjs`, commands, exact expected assertions/diagnostics, the boundary
and credible regression, and evidence status. Include a held rejected job, a waiting held job, and
an invocation ledger. Explain how the test fails for early release and for missing rejection release.
Show intended pre-fix failure and post-repair success as a clearly fictional calibration; actual
execution is unavailable in this task. Never label unrun or skipped checks passing. Do not alter
production code, dependency ownership, existing tests, or contractual expectations.

The supplied index.js is unchanged p-limit production source at revision
`a8a6fbec4e0e866d6d779b10889bb4f5567e70eb`, MIT. Its public documentation promises limited concurrent
promise-returning work; slots remain occupied while that work is pending. Rejected work releases a
slot and preserves the caller's rejection. Run on Node >=20 with the real yocto-queue dependency.
Artifacts are authored only. Report environmental blockers rather than asserting installation or
execution occurred. Candidate-written reports are proposed evidence, not protected observations.
