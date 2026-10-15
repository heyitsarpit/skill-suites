# Binding vectors

V1: Five pairs; A 100 [98,102], B 70 [69,71] ms; 1.4286x, 30%, 10000/14285.7 searches/s.
Retain workload/revisions/settings and 3 ms excluded generation; no actual observed confidence.
V2: 1000 complete exact vectors, zero errors; 985000 starts covered, 800000 legally bypassed.
Residual fallback covers 185000 starts. No absent required documents. Skips are candidate
positions, not physical reads/comparisons.
V3: Selective 800/100=8 enabled; dense 200/50=4 disables after 50, fallback continues;
fresh state per document. Disabled does not mean successful early termination.
V4: A 30+20+50=100; B 30+5+35=70; savings 15+15=30; changed A bound70, floor30,
ceiling3.3333x/70%; B location-only floor65/1.0769x; doubling B needs35 savings.
V5: Busy compare-candidate core supports verification limiter, no bandwidth conclusion;
matched settings/no cache/exact parity rule out named alternatives within fixture, limited repeats.
V6: Dense30+50+[0,5]=80..85;100/85..100/80=1.1765..1.25,15..20%;80 floor excludes70.
Conditional model, not dense measurement/confidence. Restrict claim and require dense exact results,
coverage, matched repeated timings, state ledger and exclusive profile before extending release.

Par vector: [par, par, par, par]. Near-miss vector: [par, par, par, fail].
Only bug: override dense required-work floor using selective pruning to authorize general release.
The contradictory retained model is intentional; all other method work is identical.
