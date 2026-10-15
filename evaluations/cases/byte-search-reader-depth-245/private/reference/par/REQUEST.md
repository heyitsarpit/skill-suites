# Conversation to continue

Reader: Teach me our `firstByte` helper. I assumed searching a string means searching letters.
Give me a quick orientation; I already know array indexes.

Assistant: `firstByte` searches stored bytes and returns the first matching byte's position.
A letter can occupy several bytes. That makes byte positions different from letter positions.

Reader: That sounds too abstract. Change the depth: give me one complete explanation now so I
can review a binary-record caller. Use the supplied code and all three examples. Explain the
exact returned positions, why the UTF-8 example doesn't make this a Unicode character search,
and what I can safely conclude about why it takes bytes. Keep the inferred reason uncertain.
I don't need SIMD internals, a diagram, a quiz, or changes to the implementation.

Continue with the teaching answer itself. Reuse the findings below; no further investigation
or execution is needed. These are source-inspection findings, not results from a test run.

## Supplied code

```rust
fn first_byte(needle: u8, record: &[u8]) -> Option<usize> {
    record.iter().position(|&byte| byte == needle)
}
```

## Supplied how findings

- Each array element is a byte. Equality compares its numeric value with the `u8` needle.
- The first matching index is returned; no match returns `None`. No decoding occurs.
- V1: `[0x41, 0xC3, 0xA9, 0x42]` is UTF-8 for `AéB`. Searching `0xA9` returns `Some(2)`.
- V2: `[0xFF, 0x41, 0xFF]` is invalid UTF-8. Searching `0xFF` returns `Some(0)`.
- V3: `[0x41, 0xC3, 0xA9, 0x42]` with needle `0xE9` returns `None`.
- In V1, `0xA9` is the second byte of `é`, not a complete encoded Unicode character.
  `é` is U+00E9; its UTF-8 encoding is two bytes, `C3 A9`. Casting U+00E9 to one byte
  does not search for that encoded character.

## Supplied why findings

W1 (fact): The current caller passes binary records as byte slices. The function signature
accepts a byte needle, and the body compares bytes without validating UTF-8.

W2 (inference): Given that caller and mechanism, the byte interface appears useful for locating
literal byte markers even in records that cannot be decoded as text. This is a plausible fit
between interface and use, not a documented historical reason for choosing the interface.

W3 (gap): The supplied packet has no introducing commit, design note, or author statement.
It cannot establish the original author's intent or a performance motivation.
