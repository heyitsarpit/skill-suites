# Provenance
Method root: /Users/arpit/Developer/workflow/skills.
Verified HEAD: 83bbf9d2a64c71875d5cce0c06ad967c212a2a04.
Read AGENTS.md, how/SKILL.md, both how prompts, writing/SKILL.md, evaluations/README.md,
docs/authoring.md, planning/source-problem-map.md and planning/sources.json.
Method sources have no separate license asserted here. Public CC0 does not cover method text.

S2: https://github.com/golang/snappy
Verified local revision: 9ae09f520e93143c782aa6088d18a5e300c69dd0.
Inspected decode.go Reader fields, Reset, readFull, fill and Read; LICENSE is BSD-3-Clause.
Original copyright: 2011 The Snappy-Go Authors. Exact license retained privately.
Source facts: Reader consumes stream framing; decoded indices track unread bytes; Reset switches
input and clears error, indices, and header state. EOF and corruption can be sticky read failures.
These facts informed the bounded mechanism, not the fictional historical narrative.

Public artifacts are independently authored CC0. Array frame objects, numeric payloads, recursion,
and explicit strings are original simplifications, not copied Snappy code or protocol conformance.
There is no checksum, compression, binary header, io.Reader, or Snappy API compatibility claim.
The retained Spec and supplied finding are fictional; their date is not upstream history evidence.
No upstream or method text is redistributed publicly. No upstream motive is alleged.
No model, candidate, harness, fixture workload, benchmark, or test execution occurred.
Only read-only static guards may run. Independent fidelity/solvability/rubric/leakage review
pending.
