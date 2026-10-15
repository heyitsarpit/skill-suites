A Snappy block and a Snappy stream are different layers. `Decode` takes one complete encoded
block and produces its decoded bytes. `Reader` takes framed stream bytes, validates frame
boundaries, and presents decoded bytes through the ordinary `Read(p)` interface.

Stage 1 — the block:

```text
A: complete encoded block → B: decoded bytes
```

The block begins with its decoded length. `Decode` handles that block format; it can also parse a
complete framed stream, including its identifier, chunk framing, and stream checksum.

Stage 2 — add the stream reader:

```text
C: framed Reader → A: extracted compressed block → B: decoded bytes
```

`Reader.fill` reads a four-byte chunk header. It requires the stream identifier first. For a
compressed chunk it separates the checksum, checks the decoded length, calls `Decode` on the block,
and verifies the output CRC. For an uncompressed chunk it reads raw bytes into the decoded buffer
and checks their CRC; it does not call `Decode`.

Stage 3 — return bytes to the consumer:

```text
B: decoded bytes → C: decoded window → consumer Read(p)
                              leftover → next Read; refill only when empty
```

In T1, two-byte destinations receive `AB`, `CD`, then `E`, with counts 2, 2, and 1 and nil
errors. The last call need not fill its destination. The window keeps unread decoded bytes;
another frame is read only when that window is empty.

| Trace | Result |
|---|---|
| T2 | Yields `XYZ`; the uncompressed branch checks CRC without calling Decode. |
| T3 | Zero bytes plus EOF at a header boundary is clean EOF. |
| T4 header | A partial four-byte header is corruption. |
| T4 body | An incomplete promised chunk body is corruption. |
| T5 checksum | A bad data checksum is corruption. |
| T5 first chunk | A data chunk before the identifier is corruption. |

After a corruption error, `Read` keeps returning that error until `Reset`. D1 would leave any old
error, unread bytes, and header state in place. In the buffered T6 run, resetting `i`
and `j` discards `DE`; the next stream supplies `UV`. In the error T6 run, clearing `r.err` lets
that fresh stream supply `UV` instead of returning the old error. Reset also clears `readHeader`,
re-establishing the new stream's identifier check, while retaining the allocated buffers.

The Reset documentation directly gives reuse without allocating a new Reader as its reason. The
uncompressed-path comment directly explains reading into the decoded buffer. The chunk framing,
checksums, and partial-read window support an inference that Reader handles transport boundaries
and incremental delivery around the block codec. The shallow checkout and supplied record set do
not explain why the original split was chosen or establish a speed benefit. D1 is only a
hypothetical comparison, not historical evidence.
