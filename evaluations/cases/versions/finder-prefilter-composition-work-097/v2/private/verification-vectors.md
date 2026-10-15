# Static reasoning vectors

V1: selective f+p*e=3<10; adverse=10.5>10. Reject adverse filter despite legal correctness.
V2: cold totals 3000,1020,740,360. Bulk totals 30000,10200,7170,3370.
V3: 70+330Q<1020Q gives minimum Q=1; cold maintenance remains zero.
V4: cold latency selects Finder; bulk work/latency select assembled; peaks all <=10 KiB.
V5: abc->[B]; z->[C]; empty->[A,B,C]; changed C->[A,B,C]; unknown->full recomputation.
V6: no candidate-cache savings in supplied totals; peak 9 KiB is total, not per stage.
V7: exact search 200/330 limits assembled work; aggregate latency cannot identify latency limiter.
V8: static fictional parity is not executed verification. Caller retains control of all handoffs.

Par satisfies V1-V8. Near-miss differs only at V5's z branch: [] loses C.

V9: Source excerpt supports same-needle Finder reuse and configurable heuristic-prefilter
behavior only; it does not substantiate synthetic filter/candidate stages or costs.
