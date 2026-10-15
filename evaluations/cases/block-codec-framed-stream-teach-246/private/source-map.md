# Source fact map

- E1: decode.go 24–74, DecodedLen and Decode block-only documentation.
- E2: decode.go 76–98 and 121–249, Reader framing, checksum, raw path and Read.
- E3/D1/W1: decode.go 100–109, Reset state and explicit reuse comment.
- W2: decode.go 187, direct raw read comment; no historical speed claim.
- T3/T4: decode.go 111–119 and 123, readFull allowEOF distinction.
- T5: decode.go 127–131, 169–172 and 196–199, identifier and checksum checks.
- T6: decode.go 103–109 and 237–249; snappy_test.go 1011–1046 reset test structure.
- W3: inference from E2, not a quoted author rationale.
- W4: shallow checkout observed statically; no unsupported lineage claim.

Private pins preserve exact source bytes. Public evidence restates bounded behavior
in original prose.
