# Quickstart

The block example first reads an encoded value into a byte slice, then calls `Decode`.
The archive example wraps an incoming reader with `NewReader` and consumes decoded bytes
through `Read`.
