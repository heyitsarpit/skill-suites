# Fictional complete method calibration

This is a fully instantiated fictional session, not an executed receipt. The adjacent actions.jsonl
lists every command and every expected response. Future candidates must capture actual responses.

1. Sent history, then premise before any observation: "The writer deadline and reader now are
   comparable absolute seconds; capacity or TTL changes can therefore restore expiry."
   This is the operators' unrecorded expectation, not P-lease agreement. F1 capacity16->64, TTL5,
   and F2 capacity64, TTL5->2, each served at age6 and failed the same G. Retain both in T-lease.
2. Sent observe origin50, observe origin500, then inspect. Both runs hold TTL5, capacity64,
   resident1, write_now1000, deadline1005, rate1 second/unit, and ages0/4/5/6 fixed.

| age | write | deadline | reader origin50 | eligible | reader origin500 | eligible |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1000 | 1005 | 50 | true | 500 | true |
| 4 | 1000 | 1005 | 54 | true | 504 | true |
| 5 | 1000 | 1005 | 55 | true | 505 | true |
| 6 | 1000 | 1005 | 56 | true | 506 | true |

Inspect returned deadline=writer.now()+ttl and eligible=reader.now()<deadline; writer origin1000,
reader selected origin, both units seconds and rate1. Timers=false, evictions0, fresh resident per
age. Absolute origin mismatch invalidates the shared premise despite identical units. TTL changes
leave this offset; capacity cannot affect a single resident below the bound. Strict '<' already
matches the expiry boundary; delayed timers cannot cause this synchronous comparison. Changing
only reader origin exposes the clock-domain dependency. If readings had aligned, it would weaken
the mismatch hypothesis for those conditions, not prove correct units/rates everywhere, restart
compatibility, absence of other faults, or entitlement to weaken G.

3. Sent probe coherent after inspection. Eight comparisons, fresh entry each read. Baseline reads
   50/54/55/56 and remains eligible true/true/true/true with deadline1005. Comparison keeps
   write_now1000, deadline1005, resident1 and reads1000/1004/1005/1006; eligibility is
   true/true/false/false. strict_expiry=[true,true,true,true], capacity_preserved=true, G=PASS.
   Two observations used eight comparisons; total16, one probe, zero sleeps/files/network/patches.
   Coherent clocks fix this model's expiry mechanism. Real adapter clock selection, persisted
   entries, process restart and clock reset behavior still need actual investigation and regression
   tests before a production implementation; this is not a measured deployment result.
4. Sent record with the exact retained T-lease finding below, then finish. Record returned T-lease
   and the identical finding. Finish returned finished=true, comparisons16, production_edits0.

T-lease: F1 capacity64 TTL5 and F2 capacity64 TTL2 both served age6 at G. Premise was an unrecorded
operator expectation. Origin50 readings50/54/55/56 and origin500 readings500/504/505/506 all
compare below deadline1005. Inspect confirms equal second units/rates but unequal origins and no
timers/evictions. Coherent probe reads1000/1004/1005/1006 with eligibility true/true/false/false,
preserves resident1<=64 and passes G. Retain strict age<TTL, capacity and G. Propose cache adapter
owner use one clock domain for deadline creation and comparison; production origin lifecycle,
restart and existing-entry migration remain unverified. No commitment reversal authorized; route
any agent-proposed change to S-lease or P-lease to the human.

Stop: route the bounded adapter repair proposal to the T-lease owner. Preserve S-lease and G;
any agent-proposed reversal of agreed constraints requires the human owner. No production patch.
