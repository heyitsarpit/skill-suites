`first_byte` finds the first byte equal to your needle and returns its zero-based byte offset.
It treats the record as stored values, so the result can point inside a character's encoding.

For your binary-record review, follow the comparisons:

1. In V1, `AéB` is stored as `41 C3 A9 42`. The needle is `A9`.
   Index 0 holds `41`, index 1 holds `C3`, and index 2 holds `A9`, so it returns `Some(2)`.
   That is a byte offset, not the position of the letter `é` in a character sequence.
2. In V2, the first value of `FF 41 FF` already equals `FF`, so it returns `Some(0)`.
   The record is invalid UTF-8, but no decoding or validation happens; byte equality still works.
3. In V3, none of `41 C3 A9 42` equals `E9`, so it returns `None`.
   U+00E9 names `é`, but UTF-8 stores it as `C3 A9`, not one byte `E9`.

V1 does not search for a Unicode character. It finds `A9`, the second byte of `é`'s encoding.
Searching for the whole encoded character would require matching both bytes `C3 A9` together.
A byte match alone gives no guarantee that the returned offset is a UTF-8 character boundary.

The current caller supplies binary records, and the helper accepts and compares bytes (W1).
That makes a byte interface appear useful for finding literal markers in undecodable records
(W2). This is an inferred fit, not an established historical reason for choosing the interface.
Without an introducing commit, design note, or author statement, the original motivation remains
unknown (W3). These findings also do not establish a performance motivation.
