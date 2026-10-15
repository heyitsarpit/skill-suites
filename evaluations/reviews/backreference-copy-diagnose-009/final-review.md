# Independent final review

Verdict: **PASS**. No blocking or nonblocking findings.

Snapshot SHA256: 90574bc9fb3aed4951323c17cfc1ef159a8e2a356e326045cb5321242c90822f.
Case SHA256: a31a39472b2d4020fe98dd4120665115c774489612193ac2b1e2b34f51bdbbae.

## Source and method

Pinned Snappy HEAD and all snapshot guard byte counts/hashes match. Static portable decoder
inspection confirms invalid-offset/overrun rejection, the non-overlap copy branch, increasing-order
expansion through newly produced bytes, and final-length rejection. Source fixtures agree.
Exact BSD-3-Clause notice is retained. Portable build constraints prevent attribution of this
branch to normal amd64/arm64 assembly builds. The public grammar and defect are synthetic,
independently authored adaptations; no historical upstream regression is asserted.

Artifact-only diagnose fits the requested bounded finding. It exercises failure framing, causal
judgment, competing explanations, a predicted discriminating observation, and repair direction.
No patch, Spec, workflow record, or runtime result is required. Root-cause judgment is limited to
the internally demonstrated fixture mechanism. Performance and work reduction are correctly N/A.

## Evidence and solvability

The public contract precisely defines forward reference semantics and immutable snapshot behavior.
A's input, parsed fields, ranges, zero-filled entry state, intermediate reads and final buffers
are internally consistent. At i=2, r17 reads newly produced index2=51; r18 keeps entry index2=00,
placing the first wrong byte at index4. Final cursor/status pass while byte-value acceptance fails.
B uses an already produced source; C bypasses reference expansion. Neither control proves all
parsing, invalid-input, or runtime behavior. The par answer preserves those limits and requests
one future A replay with build identity, fields, source observation and returned bytes, predicting
parse, bounds, snapshot and forward outcomes before execution.

The supplied dataset suffices without upstream knowledge. Fixture revisions and synthetic capture
conditions are explicit. No real capture authenticity, deployed build correspondence, executed
reproduction, speedup or repair verification is claimed.

## Rubric, anchors and leakage

All five mandatory par criteria independently reach 2: [2, 2, 2, 2, 2]. No compensation applies.
The complete near miss scores [2, 2, 2, 2, 0]. Exact diff changes only the repair-direction sentence
to immutable source snapshot. That preserves A's zeros and fails repetition; its false restoration
claim is the same single consequential defect. Every other finding and future obligation is synced.

Public required findings and explicit contract entail all private gates. No preferred framework,
source primitive, patch shape, or hidden runtime obligation is imposed. Seed repetition,
progressively expanded copies, and sound unlisted equivalent semantics remain valid alternatives.
Public inventory contains only request.md; private rubric, anchors, vectors, provenance and license
stay separate. The diagnostic trace supplies legitimate evidence rather than private scoring text.
Both reference REQUEST files exactly match public bytes.

## Checks and limits

Read-only packet guard passes inventory, public/private separation, all case hashes and aggregate,
external manifest placement, and immutable reference inputs. Independently verified snapshot hash,
all guard hashes and exact license bytes pass. Source and candidate programs were not executed.
Static vectors and manual anchor calibration are not model trials or runtime proof.
Only final-review.md and final-review.json were written; no case/skill edits or commits occurred.
