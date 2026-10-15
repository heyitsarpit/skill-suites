# Design an immutable byte-match value

Apply code-correctness to the supplied proposal. Return a bounded design memo, not a Spec or
implementation. Return owners (including none where appropriate), invariants, representation,
operation contracts, enforcement and verification targets. Explain which proposal lines change.

This is an independently authored design exercise. No execution or measured speed claim is sought.
Do not run anything. Give verification targets through the real public constructor/accessor
boundary;
keep suggested future checks distinct from performed evidence. No output commands are requested.

Required behavior: `Matches.build(haystack, needle)` accepts arbitrary bytes, including invalid
UTF-8.
Each input length must be at most 65535 bytes; a longer input returns `InputTooLong` before
searching.
It produces all ascending, non-overlapping byte offsets. Empty needle produces every byte boundary,
including the end. Empty haystack and empty needle therefore produce `[0]`. Inputs are immutable
borrowed byte slices during construction; the returned immutable value retains only offsets.
Each offset is stored as unsigned 16-bit, but result count may reach 65536. Accessors `offsets()`
and `count()` are total, do not repeat input-length validation, and expose no mutable storage.
No streaming, shared registry, callbacks, retries, background work or external side effects exist.

Use these public examples as binding verification targets:
- `[61 61 61 61 61]`, `[61 61]` => `[0, 2]`.
- `[c3 a9 61 ff 61]`, `[61]` => `[2, 4]`; byte offsets, without Unicode decoding.
- `[ff 80]`, `[]` => `[0, 1, 2]`.
- `[]`, `[61]` => `[]`; `[]`, `[]` => `[0]`.
- 65535 zero bytes with empty needle => 65536 offsets, first 0, last 65535.
- Either input of length 65536 => `InputTooLong`, even if no match is possible.

Explain near-limit arithmetic, construction-only validity versus state ownership, and enforcement
versus typed rejection/tests. Attack direct deserialization, casts and mutable backing-store escape
hatches. Give a termination argument with only relevant assumptions. Algorithm cost can be a simple
explicit bound; no optimization target or benchmark is required.
