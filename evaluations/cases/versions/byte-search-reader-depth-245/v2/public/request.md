# Conversation to continue

Reader: Teach me our firstByte helper. I assumed searching a string means searching letters.
Give me a quick orientation; I already know array indexes.

Assistant: firstByte searches stored bytes and returns the first matching byte's position.
A letter can occupy several bytes. That makes byte positions different from letter positions.

Reader: That sounds too abstract. Change the depth: give me one complete explanation now so I
can review a binary-record caller. Use the supplied code, source excerpt and all three examples.
Compute each returned position. Explain why the UTF-8 example can match inside a character
encoding, why that is not a Unicode character search, and what you can conclude about why this
helper accepts bytes. Keep any reason for its choice uncertain.

The helper below is original teaching code, not copied from the upstream implementation. The
source excerpt is a pinned semantic analogue. The caller and missing-history facts are fictional
context.

~~~rust
fn first_byte(needle: u8, record: &[u8]) -> Option<usize> {
    record.iter().position(|&byte| byte == needle)
}
~~~

Example inputs:

- V1 record [0x41, 0xC3, 0xA9, 0x42], UTF-8 for AéB; needle 0xA9.
- V2 record [0xFF, 0x41, 0xFF], not valid UTF-8; needle 0xFF.
- V3 record [0x41, 0xC3, 0xA9, 0x42], UTF-8 for AéB; needle 0xE9.

The binary-record caller passes byte slices. No introducing commit, design note or author
statement is supplied. These are the only caller and history facts in the packet.

Return the teaching answer itself in a few concise paragraphs and one small example table.
No execution, further investigation, SIMD internals, diagram or implementation change is needed.
