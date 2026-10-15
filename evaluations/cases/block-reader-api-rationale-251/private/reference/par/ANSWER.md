# Rationale

## Question and target

Why does the package expose a byte-slice `Decode` operation and a stream-based `Reader`? The target
is the documented boundary between the two entry points.

## What we found

- **[Direct]** The guide describes related but incompatible block and framed-stream forms. It maps
  `Decode` and `Encode` to blocks, and `Reader` and `Writer` to framed streams.
  Source: `fixture/docs/package-guide.md:6-13`.
- **[Direct]** The block form handles one value whose uncompressed byte count is known before
  compression starts. Framing supports input whose final size is not yet known.
  Source: `fixture/docs/package-guide.md:9-11`.
- **[Direct]** The API surface takes a byte slice for `Decode` and an `io.Reader` for
  `NewReader`; the quickstart demonstrates whole-value versus stream use.
  Sources: `fixture/docs/api-surface.md:3-8`; `fixture/docs/quickstart.md:3-5`.

## What we can reasonably infer

- **[Inferred]** The documented input boundary appears to explain the public API shape: callers with
  a complete block can use `Decode`, while callers with framed input can read through `Reader`.
  These documents do not establish why the original authors chose to expose both API families.

## What we do not know

The bundle contains no Git history, Plan, Spec, issue record, dated author note, or interview
(`fixture/repository-index.md:3-7`). The original historical reason for the split remains unknown.
Missing records do not prove no such rationale existed.

## Sources consulted

- `fixture/docs/package-guide.md:6-13`: format and documented use distinction.
- `fixture/docs/api-surface.md:3-8`: current signatures and service helpers.
- `fixture/docs/quickstart.md:3-5`: whole-value and stream examples.
- `fixture/repository-index.md:3-7`: local export and unavailable history.
- Searched these supplied files for `Plan`, `Spec`, `issue`, `author`, `history`, and `motivation`;
  no dated rationale or design record was present. No `.git` or issue tracker is included.
- Skipped external pages and interviews because the local export is the permitted evidence universe.

## Confidence summary

The API and format boundary is directly documented. Its explanation of the public surface is a
limited inference; original historical motivation remains unknown.
