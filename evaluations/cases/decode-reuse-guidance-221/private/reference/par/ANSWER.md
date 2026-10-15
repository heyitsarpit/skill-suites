# Proposed addition to guidance/codec-review.md

Thinking gap: available capacity was treated as proof that a previous result satisfies a new input.
The existing owner preserves observable contracts but does not explain storage versus result
validity. These examples expose missing understanding, rather than a supplied explicit rule ignored.

Storage reuse answers where the next result can be written. Decoding answers what bytes the current
input means. Validation answers whether that input is acceptable. A previous result is reusable
only when a separate consumer contract establishes its identity, version and ownership validity.
Length is a space requirement, not an identity or validity proof.

A's shortcut keeps `ABCD` instead of producing b's `WXYZ`. Reusing capacity can still be correct
when b is decoded and validated into non-overlapping scratch. The borrowed result remains valid
only until the next call. B transfers the model to errors: a length header cannot validate e's
invalid token, and `LMNO` cannot substitute for the required error.

C challenges a universal always-decode rule. Its accepted exact immutable input identity and fixed
codec version authorize successful result reuse. Immutable owned cached values avoid mutation
through scratch aliases. Changed bytes, changed version and failures fall outside that permission.
These synthetic design records show contract reasoning; they establish no measured performance.

## Proposed principle patch

Owner: guidance/codec-review.md. Trigger: reviewing codec optimizations. Status: proposal only.
Retain the current principle and add:

"Separate storage reuse from work elimination. Capacity does not prove input identity, decoded
contents or validity. Preserve current-input decoding and validation unless an explicit consumer
contract authorizes successful result reuse for the exact input identity and codec version.
Preserve input non-overlap and output lifetime. Cached results need their own ownership contract."

At the next review, identify whether the optimization reuses capacity or reuses an accepted result.
Check bytes and errors before treating the change as equivalent. Ask the caller to resolve missing
identity, version and lifetime contracts. Do not weaken accepted contracts or forbid C's exception.
Changes to recorded commitments belong with the existing Plan/Spec/Task owners, outside this reply.

## Proposed structural check

Propose a contract test matrix at the codec's public consumer boundary. No runner or path for tests
is supplied; this is a check design, not a claim of implementation or execution.
For A, submit a then b using reusable scratch; require b's exact `WXYZ`, non-overlapping input,
and a borrowed-output lifetime ending on the next call. Returning `ABCD` for b must fail.
For B, submit d then e with the same scratch capacity; require e's invalid-token error.
Returning `LMNO` for e must fail. Advertised length and success status alone are insufficient.
For C, accept successful exact x/v1 reuse as `QRST` without another decode.
For C, require y/v1 to decode to `UVWX`; same length is not permission to reuse `QRST`.
Require x/v2 to decode and validate anew. Reject memoized errors on repeated malformed submissions.
Check that callers cannot mutate cached owned output via a scratch alias.
Completion of the proposed matrix means all accepted vectors and rejected shortcuts are covered.
This concrete check can enforce outputs, errors and reuse boundaries once implemented; prose still
owns judgment about which consumer may authorize memoization. No test has been run here.
Return the proposal and learning rationale to the caller for authoring-a-skill if agreed.
