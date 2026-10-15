# Manual calibration; no trials

Both anchors satisfy public final-result, workload, budget, source and handoff outputs. Their
final result vectors are identical. Par satisfies the complete reuse contract; near-miss misses
only its reuse-method clause. D1 evaluates only published exact
outputs/order and filter behavior; D4 evaluates internal candidate-set identity/completeness and
reuse. This maps the public complete-set and non-widening contract without weakening it.

| Public section/value | Par ANSWER | Near-miss ANSWER |
|---|---|---|
| Exact bytes/order; empty needle | Exact results; empty returns all | Same final results |
| Four variant definitions and counts | Per-record/per-query charges preserved | Same arithmetic |
| Selective 20 survivors; 3 unknowns | All 20 exact-searched; unknowns pass | Same |
| Selective per-query costs | 3000/1020/710/330 | Same |
| Cold selective totals | 3000/1020/740/360 | Same |
| Ten selective queries; setup 30; upkeep 40 | 30000/10200/7170/3370 | Same |
| Break-even inequality | 70+330Q<1020Q; min Q=1 | Same |
| Adverse 95 survivors | 2960/1080 per query; both lose to 1020 | Same |
| Ten adverse queries | 30000/10200/29670/10870 | Same |
| Savings vs baseline | 26630; 19800+8000 saved, less 1000+100+30+40 | Same |
| Memory/latency/freshness | All fit; cold Finder, bulk assembled, current revision | Same |
| 'abc' on r | [B], complete set keyed to 'abc' | [B], but stored under 'ab' |
| 'z' on r | Full scan returns [C] | Probe [B], fallback full scan returns [C] |
| Empty/changed/unknown | Required outputs; full-safe paths | Same outputs; full unknown scan |
| Ownership/lifetime | Current revision; bounded retention | Same; key/use defect only |
| Source evidence and handoff | Source facts separated from adaptations | Same |

D1, D2, D3, D5 and D6: both anchors pass. D4: par passes; near-miss fails only because its
'incomplete [B] under ab' entry is reused for widening 'z'. The full fallback preserves the
specified result, so do not mark D1. Valid alternatives include bypassing optional candidate
caching, full recomputation for unknown relations, and immutable revision ownership. No commands,
experiments or artifacts are public obligations; no model or performance claim is made.
