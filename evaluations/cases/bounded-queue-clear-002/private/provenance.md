# Provenance and adaptation

Case 1, rubric 1, fixture 1. Static inspection on 2026-10-14; no source tests executed.
Source: https://github.com/sindresorhus/p-limit
Commit: a8a6fbec4e0e866d6d779b10889bb4f5567e70eb. MIT notice: source-LICENSE.txt.
Local clone: ../../evaluation-sources/p-limit, relative to evaluations/.

| Source fact | Pinned evidence |
|---|---|
| Reserve before deferred invocation; release on either result | index.js:19-47 |
| Queue admission and deferred callback | index.js:50-63 |
| Active/pending counters; optional reject-on-clear | index.js:70-88 |
| Capacity updates immediately; later admission uses current value | index.js:91-103 |
| Positive integer or Infinity validation | index.js:144-147 |
| Synchronous throws do not block later work | test.js:67-85 |
| Counter observation assertions | test.js:155-181 |
| Default clear drops backlog | test.js:184-194 |
| Rejecting clear leaves active work intact | test.js:199-214 |

The problem is an independently authored behavioral adaptation. Upstream default clearing can
leave removed caller promises pending; only rejectOnClear=true supplies rejection there.
The public contract selects unconditional rejection, a QueueCleared error, and a removed count.
It restricts capacity to finite positive integers; omits map, argument forwarding, and wrappers.
FIFO is an explicit adapted requirement, supported by the inspected queue admission shape.
Operations and API names are independently selected. Native promises, host-failure exclusions,
reentry, explicit observation points, and the deadlock boundary narrow the exercise.
Clear remains reusable; terminal shutdown and active cancellation are not imported.
These choices are adapted requirements, not assertions that all upstream modes behave this way.
Source files, source solution names, and private expectations are excluded from the public packet.

Method: to-spec/SKILL.md, references/spec-author.md, references/spec-checker.md; relevant design
owners are code-correctness, code-composition, design-for-verification, and writing.
The assigned result is a proposed contract, not implementation or a runtime correctness receipt.
