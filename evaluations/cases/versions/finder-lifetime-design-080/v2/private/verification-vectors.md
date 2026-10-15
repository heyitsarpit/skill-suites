# Static vectors, no execution

V1 Stable A: section2 yields 720us/warm batch for batch Plan and 1,100us for Direct; strict
break-even is N>10. The first Plan invocation is 1,520us including startup. Compare warm work with
the 1,000us target and state a reasoned design.
V2 Cold B: section2 yields 831.8us for baseline/batch Plan and 811.5us for Direct, against 820us.
Candidate compares the supplied alternatives and explains the target consequence.
V3 Changed singleton C: section2 yields 31.8us/batch for rebuilt Plan and 11.5us for Direct, against
15us. Section4 ab/ab then cd/cd ->0/0. Near-miss first-marker reuse would search ab in the second
stable 200-record cd batch and emit 200 absent values instead of 200 zeros. Grade the decision from
cost, target and marker validity; the reference choice is not a label requirement.
V4 Unknown D: section2 S+24P<24T and S+24P<=66; section5 bounded discriminating observation.
V5 Semantics: aba records ->0/2/absent/absent; empty ->0/0; invalid byte ->1; repeated ->0;
longer-marker and absent ->absent. Section4 complete ordered output and fresh local state.
V6 Lifetime: section4 drops before marker on normal/cancel/error; section5 original error/stop,
no interrupted-work speed claim. Five alternating complete passes/side/workload maximum.
These are predicted/derived expectations, not test receipts. Private anchors differ in one rule.
