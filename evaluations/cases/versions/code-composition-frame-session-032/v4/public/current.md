# Source and product contract

The files in `source-excerpts/` are pinned Snappy-Go source, with its license in
`SOURCE-LICENSE.txt`. The remaining contract is an independently authored symbolic product
fixture. `F1`, its error names, pull rules, immutable snapshots, and preview/replay behavior are
not claims about Snappy's wire format or API.

## Framed reader behavior

Each symbolic session starts with `Marker("F1")`. A frame has a kind and body length. A block
body carries encoded block bytes and an expected checksum; a plain body carries decoded bytes and
an expected checksum. The fixture's pure checksum verifier checks decoded bytes. A wrong marker or
checksum is `FrameInvalid`; an unknown kind is `FrameUnsupported`. A block decoder failure becomes
`FrameInvalid` and retains its original cause.

`ByteSource.pull(n)` returns zero to `n` bytes and either no terminal, EOF, or an `Error` object.
A complete target succeeds even if that pull also reports a terminal; that terminal is consumed.
For an incomplete target, a custom error wins and retains its identity. Otherwise, zero-byte EOF
at the next-frame header is `StreamEnd`; partial header EOF and any incomplete body are
`FrameTruncated`.

`read(maxBytes)` accepts a positive integer and returns owned bytes from at most one verified
frame, or `InvalidRead`, `FrameInvalid`, `FrameTruncated`, `FrameUnavailable`,
`FrameUnsupported`, or `StreamEnd`. An invalid size leaves the session unchanged. A failed frame
publishes no bytes. Later reads drain verified bytes before pulling another frame. Returned
snapshots stay unchanged after storage reuse or reset. Terminal failures and `StreamEnd` remain
sticky: valid reads return the same terminal object without another pull until reset.

`reset(newSource)` switches to a caller-owned source and clears buffered bytes, marker acceptance,
indices, and sticky terminal together. It does not close the old or new source. Calls are serial.

## Preview and replay behavior

A saved sequence contains `Read(positive maxBytes)` and `Reset(sourceName)` operations and has at
most 64 entries. Preview lists operations without pulling a source. Every execution uses the
sources supplied for that run and returns immutable indexed results for every operation. A read
failure is one result; later operations still run, and reset can recover the session. Missing
initial or reset sources return `RecipeSourceMissing` before any pull. Invalid operations or an
overlong sequence return `RecipeInvalid` before any pull.
