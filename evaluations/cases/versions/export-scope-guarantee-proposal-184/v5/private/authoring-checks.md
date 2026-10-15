# Authoring checks

The packet is a full v4 copy with case version 5 and rubric version 5; fixture version remains 1.
The public request, both reference requests, source pins, method pins, provenance, answers and all
four output copies are unchanged. The only packet changes are case.json, this file, calibration.md,
rubric.md and verification-vectors.md. All v4 candidate outputs and judgments remain outside the
packet and untouched.

C3 permits concrete new stable labels such as R3/I1 as provisional proposals. It preserves D3/R1/R2,
does not require a specific new label, authorizes no Spec edit, and forbids collisions,
duplicates or a false human-acceptance claim. Each clause may carry its own
`agent-proposed:` prefix. A separate block-level prefix may scope both clauses below
a clearly headed proposal block. A prefix inside the quoted R3 clause does not extend to I1.
The unchanged par marks both clauses; the unchanged near-miss omits only the I1 marker and
remains a single-dimension C3 failure. A concrete
mixed-workspace check meets C5; forged-input probing is optional. The public packet contains no
private rubric or calibration cues.

Static identity and copy checks only; no fixture, query, candidate, model, workload, or harness ran.
Independent review remains pending. READY is not a freeze, runtime proof, implementation or
acceptance.
