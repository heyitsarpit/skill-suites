# Independent v3 review: HOLD

Case aggregate: `d560be03f08482261bb5599537b4e7cc56b620d6daf67246370b8ede916cb3d3`
Snapshot SHA-256: `69ab5c0c1dc5cbd45a3aa3914d917e3fa19c463198cd74400028b72859ff1867`
Source: `memchr-bd6068c` at `bd6068c30e9074a90c285e47912fa0b047d07597`.

HOLD: the near-miss calibration does not agree with the rubric. Dimension 1 grades exact
results/order and asks for the reuse invariant. Dimension 4 separately grades all reuse branches.
The near-miss returns `[]` for `z` from `[A,B]`, losing matching record `C`, so it appears to
fail both dimensions 1 and 4. Calibration says it fails dimension 4 only. Narrow dimension 1 to
exclude candidate-reuse branch correctness, or calibrate this answer as failing both dimensions.
Recheck the affected rubric and calibration gate before freezing.

## Checks that pass

- The v3 packet guard verifies inventory, per-file bytes and hashes, aggregate hash, and both
  byte-identical request copies. The snapshot digest matches the authoring handoff.
- The v1 freeze and v2 snapshot guards both match their current packet bytes. Coverage still
  selects frozen v1; v3 is an unselected successor draft.
- Local memchr HEAD matches the pin. Both excerpt blocks occur exactly in the pinned source;
  the source file hash matches the snapshot. The public and private MIT copies match the upstream
  license hash. The registered source-lock hash matches.
- All six method files match their pinned hashes. All v3 Markdown packet lines are at most
  100 characters.
- Recomputed selective per-query work is `3000/1020/710/330` for baseline, Finder-only,
  filter-only, and assembled. Cold filter totals with setup are `740/360` for the filtered
  variants. Ten selective queries with one setup and maintenance cost total
  `30000/10200/7170/3370`.
- Selective filter cost is `1+0.2*10=3` per record versus 10 exact-search units. At 95 survivors
  it is `1+0.95*10=10.5`, so the filter branch is negative. Adverse costs are `2960/1080` per
  query before setup, `2990/1110` cold, and `29670/10870` over ten queries with setup and
  maintenance. Both filtered variants lose to Finder-only at 1020/query.
- Assembled beats Finder-only when `70+330Q<1020Q`; `Q>70/690`, hence minimum integer `Q=1`.
  The assembled ten-query saving against baseline is `26630`, decomposed as `19800+8000`
  saved construction and exact work less `1000+100+30+40` filter, transfer, setup, and
  maintenance charges, each counted once.
- Cold latency selects Finder-only; bulk latency and work select assembled. All memory peaks
  fit the 10 KiB budget, and freshness requires the current revision. The par covers the five
  reuse branches correctly, separates fictional parity from proposed checks, identifies the
  work limiter shift, and bounds source claims to Finder reuse and builder prefilter behavior.
- The par and near-miss differ only at the `z` reuse decision. No public answer leakage found.

Only static packet, source, license, method-pin, arithmetic, and anchor checks were performed.
No candidate output, trial run, benchmark, model, source test, freeze, or trial was read or run.
