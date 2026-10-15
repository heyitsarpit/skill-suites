# S2 source facts and adaptation

Source: https://github.com/golang/snappy , revision 9ae09f520e93143c782aa6088d18a5e300c69dd0.
File decode.go, Copyright 2011 The Snappy-Go Authors; BSD-3-Clause notice retained.
Actual source file SHA256: d18764a5aff355a9ee3bbe7619b04b9e81a2578a94de0d2347dcc59bea6813e6
License SHA256: f69f157b0be75da373605dbc8bbf142e8924ee82d8f44f11bcaf351335bf98cf

Static source facts: Decode handles block format, not stream format; destination may be reused,
source/destination must not overlap. Reader owns decoded/buf storage, indices, error and header
state. Reset switches borrowed reader, clears error/indices/header, reuses storage. readFull uses
io.ReadFull; unexpected EOF and disallowed EOF become ErrCorrupt. fill validates stream marker,
chunk shape and checksum and invokes block decoding for compressed chunks. Read/ReadByte check
stored error before fill. No source tests/benchmarks executed; no codec observations asserted.

Independent adaptation: symbolic F1 grammar, owned immutable byte snapshots, explicit typed framed
errors and retained causes, TargetRead complete-target precedence, recipes/preview/replay and
positive-size reads are fixture requirements, not upstream guarantees. Upstream Reader uses its
own vocabulary; this request deliberately asks for a composition design with translated failures.
No verbatim implementation copied. Source/license pins verified by static filesystem inspection.
Root cause N/A (design). Performance N/A (no cost claim). Verification targets are unexecuted.
