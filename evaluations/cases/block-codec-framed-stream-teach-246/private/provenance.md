# Provenance

Map 246: teach item 5, block codec versus stream framing, source S2.
Actual source: golang/snappy at 9ae09f520e93143c782aa6088d18a5e300c69dd0.
Inspected decode.go block/Reader/Reset/readFull/fill/Read and TestReaderReset in snappy_test.go.
Public is original prose with abstract ABCDE/XYZ/UV payloads. No upstream source is redistributed
publicly. D1 is an explicit authored comparison, not a fabricated historical diff.

Reset's comment provides direct allocation-reuse rationale. The raw branch comment provides direct
buffer-route rationale. Framing motivation is inferred from mechanism. Historical motivation and
speed magnitude remain unavailable: this checkout is shallow and no such record was supplied.
Private source-LICENSE.txt preserves the upstream BSD-3-Clause terms separately from CC0.
Method guidance is pinned independently; no method text is copied or claimed as CC0.
No skills-root LICENSE was found. That gap does not license method redistribution.
