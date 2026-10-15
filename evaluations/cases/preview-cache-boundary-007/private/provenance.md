# Source and adaptations

Source: https://github.com/sindresorhus/quick-lru
Pin: `a2190ebdf8e455b95a7138803d274ff5ed57ebcd`; inspected statically on 2026-10-14.
Local cache: `/Users/arpit/Developer/workflow/evaluation-sources/quick-lru`.
MIT attribution: Sindre Sorhus. Complete source notice is retained in source-LICENSE.txt.
The public fixture and both answers were independently authored, not copied source code.
No source or candidate run, model trial, historical incident trace, or benchmark was performed.

## Traceable source facts

- index.js:40-46 invokes expiry callback before deletion using Date.now(). A throwing callback can
  prevent deletion: control-flow inference, not an executed observation.
- index.js:105-118 checks expiry before returning/promoting an older entry.
- index.js:120-131 computes expiry on set and refreshes replacement expiry.
- index.js:137-157 has/peek may expire entries; peek does not promote.
- index.js:159-163 reports remaining time without removing expired entries.
- test.js:307-329 and 350-378 contain expiry/refresh and callback assertions; tests were not run.

## Explicit changed contracts

The document-preview domain, two-entry hard bound with reject-on-full, fixed TTL, single map,
sequential synchronous calls, borrowed injected monotonic clock, deadline overflow rejection,
immutable previews, authoritative reason-tagged notices, and domain failures are adaptations.
Reporting after committed removal intentionally changes the source callback-before-delete order.
Failure translation and caller-specific diagnostic closure are new public requirements.
No claim preserves upstream LRU, reentrancy, effects isolation, or eviction behavior.

## Method scope

Composition owns concerns, protocols, complete contracts, dependencies, flow, and caller shapes.
Correctness supports the entry owner's freshness/removal enforcement. Verification applies through
observable cache results, sink notices, and caller outcomes; checks are proposed only.
Work reduction applies to duplicate freshness and notice knowledge, not a timing claim.
Performance is N/A: no workload or speed target. Root-cause analysis is N/A: the public example is
hypothetical, not a reproduced incident. Describe/execute separation is N/A: each immediate
synchronous removal can directly report; a runtime work-description protocol adds no needed value.
