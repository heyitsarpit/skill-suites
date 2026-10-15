# Source provenance and adaptations

Source P2: https://github.com/sindresorhus/p-limit
Revision a8a6fbec4e0e866d6d779b10889bb4f5567e70eb, verified against local HEAD.
Local source: /Users/arpit/Developer/workflow/evaluation-sources/p-limit.
index.js resumeNext increments activeCount before invoking dequeued run; enqueue resolves an
internal promise whose continuation invokes run. run adopts result into caller resolution and
separately awaits result, catches internally, then calls next. Static inspection supports
reservation
before scheduled invocation and release after settlement; promise adoption alone is not its proof.
The enqueue comment says internal resolver preserves asynchronous execution context. This case does
not claim or test context preservation. No upstream source, tests or benchmark was executed.

Public code, contracts, domain requirements and answers are independently authored. Fixed two slots,
four waiting jobs, QueueFull, explicit owner extraction, ledger observations, no clear/resizing and
caller workflows are adaptations. No claim preserves the full upstream API. MIT source notice is
retained unchanged in source-LICENSE.txt; source copyright Sindre Sorhus.
index.js has no per-file copyright header; attribution comes from the source license.

Method: code-composition entrypoint and examples; conditional code-correctness owner handoff.
Verification uses public-boundary targets only; correctness references design-for-verification and
testing-policy are pinned as transitive supporting guidance. Work reduction applies only to avoiding
shadow state and duplicate protocol shapes. Performance/root-cause are N/A: no workload or incident.
All evidence is static authoring. Future actual evaluation remains separate and unauthorized.
