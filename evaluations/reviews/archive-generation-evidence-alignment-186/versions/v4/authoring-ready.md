# V4 authoring ready for independent review

Created: 2026-10-15T09:33:54Z.
Predecessor: `archive-generation-evidence-alignment-186/v3`.
Status: `draft_ready_for_independent_review`; no review or candidate pair yet.

V4 repairs the v3 whole-read policy gap. The supplied contract leaves the behavior open when no
committed generation can serve every page. The public request asks candidates to preserve this as
an owner decision, require resolution before final validation, and check the approved outcome. It
does not require a concrete failure, retry, or implementation mechanism. C5, V5, calibration, and
both anchors use the same duty.

The public request and both anchor requests match byte-for-byte. Both anchors stay under 300 words;
the near miss retains its single consequential E4 applicability error. Fixtures, source excerpt,
license, source pins, method pins, and prior versions are carried forward unchanged. The status
remains draft; no freeze or candidate pair exists.

Case aggregate SHA-256: `ec361e300a7799a00fb2564b461c2a84a19f1f0b94be173a7562cb84d06fde07`.
The aggregate is the SHA-256 of the sorted file inventory serialized as compact JSON with sorted
object keys; the inventory records each path, byte count, and file SHA-256.

External static snapshot manifest SHA-256:
`821af0100cce1c63a853985237c9a5d154436aa27f8562498a9ffc91d7b72c25`.
Snapshot: `evaluation-runs/archive-gen-evidence-186-v4-static-20261015T093354Z/snapshot/`.
The snapshot contains an exact copy of the 19-file v4 case packet and its manifest. No candidate,
fixture, workload, implementation, or source code was run.

Handoff: review the exact v4 packet and external snapshot. Focus on whether the open whole-read
policy is an achievable owner-handoff duty, whether every score criterion matches it, and whether
the par and near miss differ only on the intended E4 claim. Do not freeze or start a candidate pair.
