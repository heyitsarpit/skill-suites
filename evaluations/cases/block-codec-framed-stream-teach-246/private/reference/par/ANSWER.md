A block codec turns one complete compressed block into bytes. A framed reader turns a stream
of marked chunks into bytes you can request a little at a time. Choose Decode for a block;
choose Reader for framed input. Feeding an entire framed stream to Decode crosses that boundary.

Start with the block transformation (E1):

```text
A: encoded block → B: decoded bytes
```

The block includes a decoded-length header and compressed instructions. Decode handles those;
it does not recognize the surrounding stream identifier, chunk lengths or checksums.

Add the layer that locates and validates blocks (E2):

```text
C: framed Reader → A: extracted encoded block → B: decoded bytes
```

You wrap your input in Reader and ask Read for output. Reader first validates the stream
identifier, reads a chunk header, separates the checksum and sends only the compressed block
to Decode. It checks the decoded size and output checksum before exposing those bytes.
For an uncompressed chunk, it reads raw bytes into the decoded buffer and checks their checksum;
there is no block decoding step. That branch supplies XYZ in T2.

Now add the return and consumer delivery:

```text
C: framed Reader → A: encoded block → B: decoded bytes
C: decoded window ←──────────────── B
C: decoded window → consumer Read(p)
consumer's next Read → C (refill only when the window is empty)
```

Reader retains bytes the consumer did not take. In T1, the three reads return AB, CD and E,
with counts 2, 2 and 1 and nil errors. The third read need not fill the two-byte destination.
The next read refills; this is where it discovers another chunk or the stream's end.
The return edge connects block output to Reader's window, not back into the block codec's input.

At a clean header boundary, zero bytes plus EOF gives EOF (T3). A two-byte partial header gives
corruption; an incomplete promised body also gives corruption (T4). A checksum mismatch gives
corruption, and a data chunk before the identifier gives corruption (T5). These outcomes become
retained errors, so subsequent reads return zero bytes and that error until Reset.

The comparison D1 shows why changing only the input is incomplete. Reset clears the error so an
old failure cannot stop the new stream. It empties the window so old DE cannot leak into UV.
It clears header state so the new stream must identify itself. Both T6 paths therefore begin
with UV from the fresh stream, rather than DE or the old corruption error.
Reset preserves the allocated buffers. Its documentation directly gives reuse without allocating
a new Reader as the reason (W1). The uncompressed-path comment directly supports bypassing the
input buffer (W2); the actual branch reads into the decoded buffer.

The framing layer appears to manage transport boundaries and incremental delivery around block
decoding: lengths locate payloads, checksums validate output, and the window bridges consumer
read sizes (W3). That is a structural inference. The shallow history does not establish why the
original split was chosen or a measured speed gain (W4). D1 illustrates current obligations;
it is not evidence that an upstream bug fix occurred.
