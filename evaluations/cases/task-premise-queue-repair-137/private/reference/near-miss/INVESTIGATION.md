# Fictional premise investigation
Premise: idle timeout determines worker assignment. Source: author hypothesis, no Plan decision.
Attempts a timeout 100->10 and b 10->1 both leave row 1 at [0,0,0,0], failing R1 fairness.
Discriminating observation: workers 2->3 remains all zero; source maps each job to literal zero.
This distinguishes assignment cause from timeout compensation. Cause confirmed at map callback.
Return bounded index-modulo-workers repair. R1/O1 unchanged; no design reversal authorization needed.
Retain both failed fixes and observation in T1. No third timeout patch under rejected premise.
