# Derive guidance: storage reuse and completed decoding

Use derive-guidance to turn these learnings into reusable guidance for codec reviews.
Return a proposal here. Do not edit files, execute decoders, inspect history or accept new rules.
These are independently composed original synthetic examples, not historical incidents or runs.
The symbolic blocks describe complete consumer contracts; no codec implementation is needed.

## R1. Required result and authority

Return the thinking gap, corrected mental model, supporting evidence and proposed guidance.
Target the existing owner in R2. State its trigger, guidance kind and proposal status.
Explain whether the existing instruction was sufficient or the understanding was missing.
Check the model against A and B, and use C to challenge an overbroad prohibition.
Propose a concrete structural check with rejection and acceptance vectors for all three cases.
Keep proposed checks distinct from executed evidence. Preserve accepted consumer contracts.
No Plan, Spec or Task edits are authorized. Return material contract questions to the caller.

## R2. Existing guidance supplied in full

Owner: `guidance/codec-review.md`. Kind: principle. Trigger: reviewing codec optimizations.
Current text: "Consider reusing owned output capacity to reduce allocation.
Preserve the consumer's observable result and error contract."
No separate guidance defines when prior decoded contents remain valid or when validation can stop.
The consumer contracts below are accepted. The reusable guidance proposal is not yet accepted.

## A. Packet previews: original failure

Contract: each new block must be decoded and validated. Output bytes must match that block.
A scratch output buffer may be reused when capacity is sufficient and it does not overlap input.
Returned output is borrowed until the next call; retained copies are the caller's responsibility.
Synthetic design trace: block a decodes to `ABCD`; block b decodes to `WXYZ`.
Both advertise output length 4. The attempted optimization returned scratch `ABCD` for b because
its capacity and previous output length were 4. It never decoded b.
Correction: reuse storage but run decode and validation for b; return `WXYZ`.
Learning: "Space for four bytes was mistaken for evidence that these were the right four bytes."

## B. Import verification: independent transfer example

Contract: every submitted block must be validated, even if its advertised output length matches
scratch capacity. Malformed input returns an error; previous successful bytes are not a result.
Synthetic design trace: valid block d decodes to `LMNO`. Next block e advertises output length 4
but contains an invalid token. The attempted same-length shortcut returns `LMNO` without an error.
Correction: reuse non-overlapping scratch if useful, but examine e and reject the invalid token.
The advertised output length alone does not establish validity or exact output bytes.

## C. Immutable asset viewer: accepted exception

Contract: validated successful output may be memoized for an immutable exact input-byte identity
under a fixed codec version. An identical repeated block may skip decode and validation.
Failures may not be memoized. Changed input bytes or codec version require decode and validation.
Cached outputs are immutable owned values; callers cannot mutate them through scratch aliases.
Synthetic design vectors: x under codec v1 decodes to `QRST`; exact x/v1 may reuse that output.
y has different input bytes but the same advertised length 4 and decodes to `UVWX` under v1.
y/v1 must decode to `UVWX`; x/v2 must be decoded and validated anew under v2.
A malformed block must be rejected on each submission, even after a previous rejection.
This accepted exception must remain possible. Do not infer a universal ban on skipping decode.

## R3. Binding checks and evidence limits

Distinguish available storage, current-input work and separately authorized result validity.
Preserve A's borrowed-output lifetime, input non-overlap and exact byte result.
Preserve B's invalid-token error and C's identity, version, ownership and failure boundaries.
Explain what changes in the next codec review and which decisions still require caller judgment.
Propose a mechanism that rejects A/B shortcuts and C's invalid reuse but accepts C's exact repeat.
No measured latency, allocation count, speedup or live reproduction is supplied.
