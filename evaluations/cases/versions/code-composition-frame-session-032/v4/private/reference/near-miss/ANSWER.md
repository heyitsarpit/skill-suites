# Proposed design

The pinned excerpts show that `Decode` handles Snappy blocks and may return bytes backed by its
destination, while `Reader` handles streams. In the compressed path, the stream reader calls
`Decode`, checks CRC on decoded bytes, and advances its readable range only after the check.
`Reset` replaces the stream source and clears its stored error, unread indices, and header state.
Those are upstream facts. F1, `FrameInvalid`, pull-terminal precedence, immutable snapshots, and
preview/replay are independent fixture guarantees.

For the fixture, expose one framed-reading capability with `read` and `reset`; its internal layout
is a design choice. It reads a symbolic marker and frame, decodes block bodies, checks the expected
checksum, and exposes bytes only after verification. Plain bodies skip block decoding but still
pass verification. A `BlockMalformed` cause C becomes `FrameInvalid` with cause identity preserved.
A failed frame publishes no payload. Returned bytes must satisfy the fixture's owned-snapshot rule
even when internal storage is reused.

A read returns bytes from at most one verified frame. For verified ABC, `read(2)` returns AB
and the next read returns C without another pull. The next header read reports `StreamEnd`, and
both snapshots remain unchanged after reset. A non-positive size returns `InvalidRead` without
changing buffered state. Unknown kinds are unsupported; bad markers and checksums are invalid and
publish no bytes. A complete body succeeds despite same-pull EOF or a custom error, consuming that
terminal. For incomplete targets, a custom error wins with its original identity; otherwise
zero-byte EOF at a next header is clean end, while partial headers and incomplete bodies are
truncated.

Terminal framing failures and `StreamEnd` are sticky: a valid repeat returns the same object
without a pull. After a decoder failure with cause C, another valid read returns the same sticky
`FrameInvalid` object. Reset to a caller-supplied source clears unread bytes, indices, and
marker acceptance without closing either source, but retains the sticky terminal. If BC was
buffered, it cannot leak after reset; a new source must establish F1 before plain data is
accepted. Reset to F1/plain Z still returns the old `FrameInvalid`, not Z. Earlier snapshots
remain unchanged; this violates the recovery contract. An incomplete source target with
custom cause E instead returns sticky `FrameUnavailable` retaining E until reset.

Preview lists a saved sequence without pulling any source. Every replay starts with independent
reader state, uses the sources supplied for that run, and returns immutable indexed results. A
failed read is recorded and later reset/read operations continue. Missing source names and invalid
or overlong sequences fail before pulls. The symbolic framing, error translation, and replay need
product-specific integration checks; no source test or runtime observation is claimed here.
