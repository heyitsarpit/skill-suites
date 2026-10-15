# Provenance and adaptation

Case version 2; rubric version 2; fixture version 1. Static source inspection on 2026-10-14.
Source: https://github.com/honojs/hono
Commit: `588ec13fa68ea44fed1b5e1b503341db2bf09d70`.
License: MIT; full notice retained in `source-LICENSE.txt`.
Source clone: `/Users/arpit/Developer/workflow/evaluation-sources/hono`.
From the skills Git root, the clone is `../evaluation-sources/hono`.
The source lock resolves its checkout path relative to `skills/evaluations`.

The packet and examples are independently authored behavioral adaptations. No implementation
source is supplied to candidates. Upstream solution families must remain outside public context.
All source paths below are relative to the pinned clone. Line ranges identify inspected code
or assertions; they are not execution receipts.

| Fact | Evidence |
|---|---|
| Ordered scan, ALL, global stars | src/router/linear-router/router.ts:25-39 |
| Terminal slash wildcard boundary | src/router/linear-router/router.ts:41-60 |
| Named segments, empty rejection, repeated name | src/router/linear-router/router.ts:78-124 |
| Literal and one trailing slash for named routes | src/router/linear-router/router.ts:125-143 |
| Reserved-name assertions | src/router/common.case.test.ts:84-92 |
| Prototype-safe parameter maps | src/router/linear-router/router.ts:7,78 |
| Separate captures, first repeated name | src/router/common.case.test.ts:299-329 |
| Global root matches | src/router/common.case.test.ts:345-370 |
| Terminal wildcard base and boundary | src/router/common.case.test.ts:412-432 |
| Empty capture, duplicate registration | src/router/common.case.test.ts:881-909 |
| Interleaved ALL and method matches | src/router/common.case.test.ts:945-974 |
| Router-specific trailing-slash exception | src/router/linear-router/router.test.ts:27-29,53-65 |

Root `//`, repeated trailing slash rejection, `__proto__`, and `/assets//` are derived from the
inspected implementation, not explicit upstream assertions. The public contract discloses them.
No upstream tests, reference implementation, benchmark, evaluation, or trial answer ran.
The source workload in benchmarks/routers/src/tool.mts:13-26 and
benchmarks/routers/src/hono.mts:8-22 informed the build/read distinction only. The supplied size/mix
is synthetic, not production or measured data.

Adaptations: a restricted ASCII language; no optional/custom regex/middle or bare-prefix star;
string handlers; a flat Match list rather than upstream's wrapped tuple result; explicit immutable
snapshot grant and valid-input grant. Upstream add remains callable after match
(src/router/linear-router/router.ts:15-23). Immutability is not represented as preserved upstream
behavior.
No application dispatch, URL handling, or router fallback contract is imported.

Authoring references: skills/AGENTS.md, skills/outline.md, to-spec/SKILL.md and its
references/spec-author.md, design-for-verification, design-for-performance, work-reduction,
and fix-root-causes. They inform private criteria, not candidate instructions.
The intended artifact is a proposed technical contract, not a workflow syntax exercise.
No CLI artifact edits, full to-spec orchestration, or implementation handoff are requested.
