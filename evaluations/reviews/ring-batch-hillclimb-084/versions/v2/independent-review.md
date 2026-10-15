# Independent v2 review: HOLD

Case aggregate: `ff4252e1873e157e4b29d9a5f871ea044560ea7078ec5505aa51c2bf819fe4e3`
Snapshot file SHA-256: `019f83ca3e3ccc34bd4c71fb1e94dedcaecfaebc072ec048fe87a79a83720ea5`
Source: `groupcache-2c02b82` at `2c02b8208cf8c02a3e358cb1d9b60950647543fc`.

Packet guard, exact request copies, syntax, format, Markdown line limits, source pin and
license checks pass. The public eight-minute clock includes the declared setup and record duties.
No workload, candidate, source test, profile or model trial was run.

HOLD for two blockers:

1. The hidden expected output and rubric require a reject/no-keep endpoint, while the public request
   allows a valid keep and stops at target.
2. The par profile reports 1,000 generations/s for an 8-generation batch (8 ms). Its worker runs
   three warmups plus one timed batch, requiring at least 32 ms. The embedded profile totals 10 ms
   (100 × 100 µs), and its nodes have no root/call-tree links.

Make grading outcome-neutral and repair the fictional profile/timing values. Other packet, source,
syntax, format, line and workload arithmetic checks pass. No runtime/profile execution was done.
