# Static reasoning vectors

V1: Recompute all four selective per-query alternatives, cold totals, and ten-query totals from
    public counts; match private/cost-ledger.md.
V2: With one setup and maintenance charge, 30+40+330Q < 1020Q; minimum integer Q is 1.
V3: Recompute all four adverse per-query costs, cold totals, and ten-query totals from 95
    survivors; match private/cost-ledger.md.
V4: Filter test plus expected exact-search work is 1+0.2*10 = 3 per record and
    1+0.95*10 = 10.5 at 95 survivors. Compare with 10 exact-search units. Shared savings are
    26630 = 19800+8000-1000-100-30-40.
V5: Cold latency permits Finder-only; selective bulk work and p95 favor assembled. Peaks
    1/2/8/9 KiB fit the 10 KiB budget. Freshness requires current-revision results.
V6: On r, 'abc' returns [B], 'z' returns [C], and empty returns [A,B,C]. After C changes to
    'ab' on r+1, 'ab' returns [A,B,C]. Unknown relation requires full current-revision search.
V7: Final outputs match between anchors. The near miss stores [B] under 'ab', probes it for 'z',
    then falls back to a full scan returning [C]. D1 passes; the single reuse defect fails D4.
V8: No candidate-cache savings enter the supplied work or memory captures; 9 KiB is assembled
    total peak memory. Exact search contributes 200 of 330 assembled selective work units.
V9: Supplied result parity is fictional; no checks ran. Verification is proposed, and the caller
    controls any later handoff.
V10: The excerpt supports same-needle Finder reuse and configurable heuristic-prefilter behavior
     only. The filter, candidate reuse, and captures remain task adaptations or fictional inputs.
