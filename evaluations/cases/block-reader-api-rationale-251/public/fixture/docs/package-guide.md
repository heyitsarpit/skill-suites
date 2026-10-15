# Package guide

This original case adaptation records documented public behavior. It is a synthetic fixture,
not an upstream excerpt or release history.

The package exposes block and framed-stream representations of compressed data.
The representations are related, but one cannot be read as the other.

The block interface handles one encoded value at a time. Its uncompressed byte count is known
before compression starts. The framed-stream interface supports input whose final size is not yet
known.

Decode and Encode use the block representation. Reader and Writer use framed streams.
