# API surface

`Decode(dst, src []byte)` returns decoded bytes from one complete block.
`NewReader(src io.Reader)` exposes framed-stream data through an `io.Reader`.
`Reader.Reset(src io.Reader)` switches the reader to a new input.

The service helper `decodeOne` receives a `[]byte` and calls `Decode`.
The helper `readArchive` wraps an input reader with `NewReader` and reads to EOF.
