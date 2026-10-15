# Static vectors, no execution

V1 Stable A: section2 yields 720us/batch, N>10, one setup, 512 bytes; section3 selects reuse.
V2 Cold B: section2 811.5us Direct versus831.8us Plan; section3 selects Direct.
V3 Changed singleton C: section2 11.5us Direct versus31.8us Plan; section4 ab/ab then cd/cd ->0/0.
Near-miss first-marker rule would search ab in the second stable 200-record cd batch and emit
200 absent values instead of 200 zeros. Direct changed-singleton branch remains independently
covered.
V4 Unknown D: section2 S+24P<24T and S+24P<=66; section5 bounded discriminating observation.
V5 Semantics: aba records ->0/2/absent/absent; empty ->0/0; invalid byte ->1; repeated ->0;
longer-marker and absent ->absent. Section4 complete ordered output and fresh local state.
V6 Lifetime: section4 drops before marker on normal/cancel/error; section5 original error/stop,
no interrupted-work speed claim. Five alternating complete passes/side/workload maximum.
These are predicted/derived expectations, not test receipts. Private anchors differ in one rule.
