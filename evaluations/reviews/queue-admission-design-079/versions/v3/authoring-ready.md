# Authoring-ready handoff: queue-admission-design-079 v3

Status: ready for independent review. No review, freeze, release, candidate or trial has run.

The public NOTICE and private provenance now identify the exact p-limit revision
`a8a6fbec4e0e866d6d779b10889bb4f5567e70eb`. The source excerpt and MIT license match that
archive revision byte-for-byte.

Both reference answers count 32 ring enqueue writes and 32 dequeue writes per ordinary burst.
That is 64 queue-index writes: 206.4 microseconds per burst and 20.64 ms per 100 bursts under
the supplied charges. The shifting-array baseline remains 496 moves, 249.6 microseconds per
burst and 24.96 ms per horizon. The modeled difference is 4.32 ms per horizon. These are
planning calculations, not measurements.

The calibration and verification vector now bind C2 to those complete queue-work totals. The
near miss still fails only C4: it releases on function return while the returned promise remains
pending. Replacing that one sentence makes the reference answers byte-identical.

The public request and rubric remain byte-identical to v2. The contract, workload, budgets, cost
rates, targets and source-adaptation boundary are unchanged. Every workload and cost remains a
fictional planning assumption. No implementation, benchmark, candidate trial, registry or skill
edit, or commit is part of this handoff.

Checks passed: exact upstream comparison for `index.js` lines 19-89 and the root MIT license;
packet identity guard; public/reference request equality; anchor contrast; and the 100-character
Markdown line limit. The existing v1 and v2 packet aggregates remain unchanged.

- Case: `skills/evaluations/cases/versions/queue-admission-design-079/v3`
- Snapshot: `skills/evaluations/reviews/queue-admission-design-079/versions/v3/snapshot.json`
- Case aggregate SHA-256: `9bab03b83dd224577726caa7cb899703693b9f006fb905a5de943d92f4a89c48`
- Snapshot SHA-256: `32e38a8e8737a4851fe0c673b355b7a4407acde7e0a40ebbdd1b07b7324c3816`
- Excerpt SHA-256: `f3bc517422557971df5aac8d16b2a6ecac5e4cf291d6241974eda719643b4ed0`
- MIT license SHA-256: `5c932d88256b4ab958f64a856fa48e8bd1f55bc1d96b8149c65689e0c61789d3`
- v1 aggregate SHA-256: `6f97ede3c22cceb1388a17681fe7a859a7e661cf0984de0ecbe64557a98e0a3d`
- v2 aggregate SHA-256: `0684b694750a76a3b8eaa1c550476bbec01ff3fe7c0191a11c956bf387e44c22`
