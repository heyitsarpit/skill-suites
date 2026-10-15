# Teach me the block codec and framed reader

I know what compression does, but I confuse a compressed block with a framed stream.
Give me the complete explanation now. I am learning this interface, not requesting changes.
Explain the definition, problem, mechanism and reasons in plain language through my use of it.
Build a useful diagram in three stages: A → B, add C, then add the return edge.
Explain the supplied change comparison and every trace below. Preserve rationale confidence.
Do not quiz me, pause for another turn, list functions, or return implementation artifacts.

## Bounded evidence packet

These are original teaching abstractions of inspected Snappy-Go behavior, not copied source.
Labels refer to this packet; observations are static, not executed results.

E1. Block path: Decode consumes a complete encoded block slice and returns decoded bytes.
A block starts with its decoded-length varint. The low-level decoder processes the remaining
block encoding. Decode does not parse stream identifiers, chunk headers or stream checksums.

E2. Stream path: NewReader wraps an io.Reader holding framed bytes. A frame has a four-byte
chunk header: type and three-byte little-endian length. The first chunk must identify the stream.
A compressed data chunk contains a four-byte checksum followed by one encoded block.
Reader removes the checksum, checks decoded length, invokes Decode on that block and verifies CRC.
An uncompressed data chunk contains checksum plus raw bytes; it does not invoke Decode.
Reader exposes decoded bytes through Read(p), keeping the unused bytes in decoded[i:j].
When that window empties, the next Read obtains another frame. Read copies at most p's capacity;
it need not fill p or consume the whole stream. Errors are retained until Reset.

E3. Reset switches the underlying input and clears the retained error, i, j and readHeader.
The allocated decoded and input buffers remain available for reuse.

## Change comparison

D1 is an illustrative comparison against a deliberately incomplete teaching variant.
It is not an upstream commit or a claim about a past implementation.

    incomplete variant: switch underlying input only
    inspected Reset:    switch input; clear error; empty byte window; require identifier again

Explain why each added reset matters when using a second stream.

## Rationale records

W1. The inspected Reset documentation explicitly says reuse avoids allocating a new Reader.
W2. The inspected uncompressed branch comment explicitly favors reading straight into the
    decoded buffer rather than through the input buffer.
W3. Given chunk lengths, checksums and partial consumer reads, the separate framing layer
    appears to manage transport boundaries and incremental delivery around block decoding.
    This is an interpretation of structure, not an author's historical explanation.
W4. The available checkout has shallow history. No supplied record explains why the original
    block/stream split was chosen or quantifies a speed benefit. Do not invent either.

## Trace inputs

T1. A valid framed stream contains its identifier, then a compressed chunk decoding to ABCDE.
    The consumer calls Read with a two-byte destination three times.
T2. A valid uncompressed data chunk contains XYZ and a correct checksum.
T3. After consuming a valid stream, the next four-byte header read receives zero bytes and EOF.
T4. A next header supplies only two bytes then EOF. Separately, a promised chunk body ends early.
T5. A complete data chunk has the wrong checksum. Separately, the first chunk is a data chunk.
T6. In a separate run of T1, the consumer takes ABC with a three-byte destination.
    Reset is called while DE remain buffered, using a fresh valid stream yielding UV.
    Separately, Reset follows a retained corruption error, using the same fresh valid stream.

Teach the relationship, not a tour of every chunk type. Treat valid payloads and CRCs as supplied.
