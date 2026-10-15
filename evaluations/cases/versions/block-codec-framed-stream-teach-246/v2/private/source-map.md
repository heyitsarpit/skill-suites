# Source fact map

- Decoded-length varint: `decode.go` 30-43.
- `Decode` block boundary: `decode.go` 50-74.
- Reader constructor and stream boundary: `decode.go` 76-98.
- Reset state and direct reuse comment: `decode.go` 100-109.
- EOF versus incomplete input: `decode.go` 111-119.
- Header and first-identifier validation: `decode.go` 121-138 and 203-219.
- Compressed block/checksum route: `decode.go` 143-174.
- Uncompressed direct-buffer/checksum route: `decode.go` 176-201.
- Consumer window and sticky error: `decode.go` 236-249.
- Trace premises and D1: `public/fixture/traces.md`; these are authored, not source history.

The public packet includes only these exact source excerpts, input premises, and the learner's
question. It does not include the former E/W mechanism/rationale summaries.
