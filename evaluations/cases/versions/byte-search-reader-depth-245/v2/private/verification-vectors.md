# Public obligation bindings

- Reader's latest turn: complete binary-caller explanation now; no forced follow-up.
- Helper and source signature: byte equality, first matching index, absent-match behavior.
- V1 input: first 0xA9 is at zero-based position 2; it is inside the C3 A9 encoding.
- V2 input: first 0xFF is at position 0; no UTF-8 decoding is required.
- V3 input: no 0xE9 byte occurs; U+00E9 is represented by C3 A9 in the supplied UTF-8 string.
- Caller/history facts: state fact separately from inferred utility; do not claim historical or
  performance motivation.
- Form and scope: concise teaching prose and one table; no execution, SIMD detail or code change.

Positions follow from the literal input arrays and source contract. Nothing was executed.
