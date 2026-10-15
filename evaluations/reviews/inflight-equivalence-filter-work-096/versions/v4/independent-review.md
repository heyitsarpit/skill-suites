# Independent review: inflight-equivalence-filter-work-096 v4

- Reviewer: `/root/lane_performance/review_096v4`
- Verdict: **HOLD**; not ready for a trial
- Reviewed: `2026-10-15T09:16:34Z`
- Case aggregate SHA-256:
  `0f968533d201173d6ef2187b45acd9f703baed4f30d55fbecf5652fd2e4ec9db`
- Snapshot JSON SHA-256:
  `a4bfe5bab39091210e2ee06d784072c79ff02ac692efdcba98babcde6e813571`

The v1, v2, v3 and v4 packet guards pass. Each version matches its saved inventory, file sizes,
hashes and aggregate; each public request matches both anchor requests. The v4 public request
matches its private anchor requests byte-for-byte. The six method-pin hashes match the current
work-reduction skill, lifecycle reference, design-for-performance, optimize-software,
keep-intent-aligned and to-spec files.

Both source checkouts are at the pinned full commits. The groupcache excerpt exactly matches
`singleflight/singleflight.go:23-63` at
`2c02b8208cf8c02a3e358cb1d9b60950647543fc`; the memchr excerpt exactly matches
`src/memmem/searcher.rs:965-992` at
`bd6068c30e9074a90c285e47912fa0b047d07597`. The public links resolve to those pinned files,
and the full commit IDs appear beside them. The included Apache-2.0 and MIT license texts match
their source checkouts byte-for-byte. Provenance, NOTICE, source ranges and `case.json` agree.
The adaptations are clearly separated from upstream behavior and Task Lookup claims.

The public workload and contract support the private arithmetic. Independently recomputed totals
are baseline 4020, sharing-only 3090, filter-only 3020 and assembled 2090. The assembled savings
are 1930 units. Direct shapes perform zero tests and 200 validations; filtered shapes test 200
entries and validate 80 survivors. Sharing removes 1000 load units once and adds 70; filtering
removes 1200 validation units and adds 200. All shapes retain 20 audits and return ordered
matches A,E,G. Loader effects are 20/10/20/10. One active pair retains 320 bytes, below the
400-byte limit. The assembled work total is 10 below its cap. Supplied latency captures remain
fictional and separate from work arithmetic; only filter-only and assembled meet 18 ms.

The noncompensating rubric binds all five dimensions to public requirements. Calibration and
vectors agree with it. Both anchors preserve the five-field semantic identity, overlap and
retirement rules, full tuple/error delivery, per-caller audits, complete results, effect counts,
separate budgets and bounded handoff. Their requests are exact copies of the public request. The
near miss differs from par only on the consequential changed-policy sharing decision, which
correctly fails equivalence even though its later proposed check asks for independent loads.

**Blocking finding:** the candidate-facing request gives away the work-reduction strategy that
the named skill should discover. The source headings name pending-call coordination and candidate
filtering (lines 20 and 71), and their excerpts demonstrate both. The request then defines the
optional candidate-test stage and explicitly names baseline, sharing-only, filter-only and
assembled alternatives (lines 130-134). Its numbered Return now section also prescribes the
skill's sequence: choose reductions, price their composition, enumerate results/checks, then hand
off (lines 164-177). A trial would mainly measure arithmetic and compliance with a supplied
recipe, not whether the work-reduction method discovers and selects suitable reductions.

Keep the workload and contract facts, including semantic equality, overlap, candidate outcomes,
costs, lifetime and budgets. Remove the public recipe and named stage combinations, and ask for
the candidate's bounded finding in its own structure. Move the strategy-demonstrating excerpts
out of the candidate-facing input unless their use is itself the intended evaluation. Then update
the rubric and anchors to grade required behavior and sound derived alternatives without making
the hidden recipe the answer key.

Static packet, source and method review only. No case bytes, product code, tests, benchmarks,
candidate response, trial, freeze, skill, registry or commit were changed or run.
