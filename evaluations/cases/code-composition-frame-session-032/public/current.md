# Existing contracts: bounded independent fixture

This is an independently authored contract sketch, not Snappy bytes or an executed capture.
The existing BlockCodec is reusable by archive import and framed reading.
BlockCodec.decode(raw, limit) accepts an immutable byte snapshot and maximum decoded length.
It returns owned immutable DecodedBlock bytes or BlockMalformed / BlockTooLarge, with diagnostic
cause. It alone knows block encoding. No stream marker, checksum or I/O belongs to this boundary.

ByteSource.pull(targetLength) fills one target and returns TargetRead {bytes, terminal}.
bytes length is between zero and targetLength. terminal is null, EOF, or an arbitrary Error object.
If bytes length equals targetLength, the target succeeds even when terminal is non-null; that
terminal is consumed with that pull. No later delivery of that same terminal is implied.
With an incomplete target, EOF at zero bytes is clean only at the next-frame boundary.
Partial next-frame header, or any incomplete body including zero bytes, is FrameTruncated.
An incomplete target with a custom Error becomes FrameUnavailable retaining that exact cause;
custom Error takes precedence over truncation. Source read failures are sticky until reset.
ByteSource is caller owned. Reader does not close it; reset does not acquire or close sources.

Frame grammar (symbolic, not a binary format): Marker("F1") must precede data in each session.
Each frame is Header(kind, bodyLength) + Body(bodyLength).
kind is marker, block, or plain. Unknown kind is FrameUnsupported.
marker body must be "F1"; incorrect marker is FrameInvalid.
block body is {expectedChecksum, encoded}; plain body is {expectedChecksum, decoded}.
ChecksumVerifier.matches(decoded, expectedChecksum) is an existing pure capability.
Checksum mismatch is FrameInvalid. BlockCodec failures become FrameInvalid with original cause.
FrameReader.read(maxBytes) returns an owned immutable byte snapshot of up to maxBytes or
StreamEnd / FrameInvalid / FrameTruncated / FrameUnavailable / FrameUnsupported.
maxBytes must be a positive integer; invalid input returns InvalidRead without changing session.
No failed frame publishes bytes. Once a frame is verified, subsequent reads drain its buffer
before asking the source for another frame. A read returns bytes from at most one verified frame.
All terminal frame failures and StreamEnd remain sticky: repeated valid reads return the same
failure object and make no source pulls. reset(newSource) clears sticky failure, unread bytes,
header/marker acceptance and indices together. Storage capacity may be reused.
Old returned byte snapshots remain unchanged after read or reset. No concurrent calls are allowed.

Current composition exposes loadHeader, pullBody, decodeIntoScratch, checkChecksum,
copyOut and clearError separately. Archive import has copied block-format checks.
The user of the reader must currently coordinate every stage and remember reset fields.
A preview tool and a replay tool also store source handles, cursors and lastError inside recipes.
Preview needs to list the same bounded sequence of actions without reading a source.
Replay needs to run one saved recipe twice against independently supplied sources.
Recipe operations are Read(positive maxBytes) and Reset(sourceName); the immutable sourceName
identifies a caller-supplied source, not an open handle. Recipes are bounded to 64 operations.
The caller chooses operation order and whether to create another recipe after failure.
Executing a saved recipe must create a fresh reader session on each run, resolve source names
from the run's supplied map, and return immutable indexed results for every operation.
A failure result does not stop later recipe operations; a later Reset may recover the session.
Missing initial source or Reset source returns RecipeSourceMissing before any operation executes.
Invalid operations or excess length return RecipeInvalid before any operation executes.
Preview lists operations only; it establishes no successful reads or valid frame contents.
