# Authoring-ready handoff: queue-admission-design-079 v4

Status: ready for independent review. No review, freeze, release, candidate or trial has run.

Change note: the baseline ledger now charges 32 waiting-array enqueue writes separately.
The public prompt clarifies this accounting in one sentence.

The array baseline performs 496 descriptor shifts plus 32 enqueue writes, for 528 queue
operations. With 200 microseconds of common scheduler work, it costs 252.8 microseconds per
burst and 25.28 ms per 100-burst horizon. The ring remains at 64 writes, 206.4 microseconds per
burst and 20.64 ms per horizon. The modeled delta is 464 operations, 46.4 microseconds per
burst and 4.64 ms per horizon. These remain planning calculations, not measurements.

Both anchors, calibration and verification vector use the corrected totals. The near-miss still
fails only C4, on release at function return while its promise remains pending. The public request
adds only the enqueue/shift accounting clarification; its contract, workload, budgets, cost rates,
targets and source boundary remain unchanged. The rubric is unchanged at version 2.

The p-limit revision, source excerpt and license remain unchanged from v3. The excerpt matches
`index.js` lines 19-89 at pinned revision
`a8a6fbec4e0e866d6d779b10889bb4f5567e70eb`; the root MIT license also matches byte-for-byte.

Checks passed: packet identity guard; both reference requests equal the public request; the anchor
diff contains only the settlement-lifetime sentence; calibration, rubric and vector agree; authored
Markdown lines stay within 100 characters. The v1, v2 and v3 packet aggregates are unchanged.
No benchmark, implementation, candidate trial, registry or skill edit, or commit was performed.

- Case: `skills/evaluations/cases/versions/queue-admission-design-079/v4`
- Snapshot: `skills/evaluations/reviews/queue-admission-design-079/versions/v4/snapshot.json`
- Case aggregate SHA-256: `ae20d859bfd46a657e90ac10670f62f95f76768976546ac934a5727d75404b8f`
- Snapshot SHA-256: `a5b7ca59d7a8857b87168bde7b0787259af14ee23bab1f5d5c496e39e4a0d4ee`
- v1 aggregate SHA-256: `6f97ede3c22cceb1388a17681fe7a859a7e661cf0984de0ecbe64557a98e0a3d`
- v2 aggregate SHA-256: `0684b694750a76a3b8eaa1c550476bbec01ff3fe7c0191a11c956bf387e44c22`
- v3 aggregate SHA-256: `9bab03b83dd224577726caa7cb899703693b9f006fb905a5de943d92f4a89c48`
