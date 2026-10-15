# Static reasoning vectors

V1: selective filter work 3<10; adverse 10.5>10. Reject adverse filter despite correctness.
V2: cold totals 3000,1020,740,360. Bulk totals 30000,10200,7170,3370.
V3: 70+330Q<1020Q gives minimum Q=1; cold maintenance remains zero.
V4: cold latency selects Finder; bulk work/latency select assembled; peaks all <=10 KiB.
V5: abc->[B]; z->[C]; empty->[A,B,C]; changed C->[A,B,C]; unknown->full recomputation.
V6: no candidate-cache savings in supplied totals; peak 9 KiB is total, not per stage.
V7: exact search 200/330 limits assembled work; aggregate latency cannot identify latency limiter.
V8: static fictional parity is not executed verification. Caller retains control of all handoffs.
V9: Source excerpt supports same-needle Finder reuse and configurable heuristic-prefilter
behavior only; it does not substantiate synthetic filter/candidate stages or costs.
V10: adverse filter-only 2960/query, cold 2990; assembled 1080/query, cold 1110.
Both lose to Finder-only at 1020; filter-only preserves per-survivor Finder builds.

Par satisfies V1-V10. Near-miss differs only at V5's z branch: [] loses C.
