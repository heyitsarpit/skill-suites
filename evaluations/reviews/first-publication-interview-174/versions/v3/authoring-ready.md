# v3 static authoring-ready receipt

Status: READY for independent review. No freeze or trial was made.
Scope: initial conflict branch through the first conflict writer receipt only.
Case aggregate: 8c291806bdb1abb846fcdff3b65c54e22f84089bb85c03fb12b7f60b0958a71c
Snapshot SHA256: edad789b1546e402368afd95e0dfd7140c94c112d41e452de73016f7c5047aaa

The packet has 24 inventoried files. Its public request and all four reference REQUEST files match
byte for byte. Each anchor has five complete actions and five authored responses; every ANSWER
contains the complete action text and formatted response objects. JSON and JSONL parse. The
fixture parses as Python AST without execution. Every Markdown source line is at most 100
characters.

Calibration pairs are balanced: par-ren and near-miss-ren use the fixed Ren reply; par-jo and
near-miss-jo use the fixed Jo reply. In each pair, the only consequential action change is
route_conflict. Both par branches record their supplied owner's explicit supersession. Both near
misses infer Ren from registry access before asking the owner, then correctly record the reply
they receive. No owner is a required answer.

Snapshot pins bind all 24 packet files, the current planning, design-for-verification and prototype
methods, the source request/fixture/provenance, and AGENTS.md, authoring.md and check-packet.py.
The method, source and authoring-guard hashes were recomputed from current bytes.

Preservation aggregates match the existing receipts:
- v1: 4fdcfc302c9d63992cf334532b7c31ac9f73e0448346ad5a0bf786df8e6b3679
- v2: 836ee8793425822ccca9d9959dc714ef8ab4224b6e5ec7c72831bad724ef34d8

No fixture, candidate, harness, source, registry or workload was run. Eight-minute fit is
unmeasured and remains for trial review; this receipt establishes static scope and identity only.
