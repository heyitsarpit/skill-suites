firstByte compares the needle with each stored byte and returns the first matching zero-based
byte position. It does not search decoded letters.

| Example | Result | Why |
|---|---|---|
| V1 | Some(2) | 0xA9 is the third byte, inside the UTF-8 bytes C3 A9 for é. |
| V2 | Some(0) | The first byte already equals 0xFF; invalid UTF-8 does not stop byte comparison. |
| V3 | None | The bytes contain C3 A9, not the single byte 0xE9. |

So V1 can match part of a character's encoding. It does not establish a character boundary:
finding 0xA9 is different from finding the two-byte sequence C3 A9, and U+00E9 is not encoded
as one byte E9.

The supplied caller passes binary records as byte slices. Given that use and the byte interface,
it appears useful to find literal markers without decoding the record. That is an inference about
fit, not a documented reason the author chose the interface. The packet supplies no historical
or performance rationale.
