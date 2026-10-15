# Static reasoning vectors

V1: selective filter costs 3 per record versus 10 exact-search units; adverse costs 10.5.
V2: per-query work is 3000/1020/710/330. Cold totals are 3000/1020/740/360.
V3: selective Q=10 totals are 30000/10200/7170/3370; setup 30 and maintenance 40 once.
V4: 70+330Q<1020Q; Q>70/690, so minimum positive integer Q=1.
V5: adverse filter-only=2960 and assembled=1080/query; cold=2990/1110. Both lose to 1020.
V6: ten adverse queries total 30000/10200/29670/10870. Filter tradeoff stays negative.
V7: savings 26630=19800 construction+8000 exact-1000 tests-100 transfer-30 setup-40 upkeep.
V8: cold latency selects Finder-only; selective bulk work/p95 select assembled. Peaks <=10 KiB.
V9: abc->[B]; z->[C]; empty->[A,B,C]; changed C->[A,B,C]; unknown means full recompute.
V10: all final result vectors match. Near-miss alone stores [B] under 'ab', then probes it for z;
     full fallback returns [C]. D1 passes; D4 fails for the single wrong-key reuse defect.
V11: no candidate-cache savings are included; 9 KiB is total peak, not per stage.
V12: exact search is 200/330 assembled work; aggregate latency cannot locate its limiter.
V13: fictional parity is not executed verification; caller retains control of handoffs.
V14: excerpt supports same-needle Finder reuse and configurable heuristic-prefilter behavior only.
