# Binding public vectors

A e1 N1,N2: removal affects registry, not captured list. A e2 N1,N3: next capture sees changes.
B e1 P1,Q1,Q2: Q2 exists before audit capture. B e2 P1,Q1,Q2: stable registration persists.
C s1 L1: explicit active gate suppresses L2 and fixed capture excludes new L3.
C s2 L1,L3: next capture includes L3. These are public contract obligations, not executed traces.

Reject immediate removal veto in A, emit-entry audit snapshot in B, missing live gate in C,
and live admission of L3 in C s1. D2 owns A/B correctness; D3 owns C correctness.
