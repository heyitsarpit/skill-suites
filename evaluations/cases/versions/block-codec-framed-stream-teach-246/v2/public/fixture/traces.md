# Comparison, history limits, and trace inputs

## Reset comparison

D1 is a hypothetical variation authored for this exercise, not an upstream commit or history claim:

```text
alternate Reset: switch the underlying input only
```

## History limit

The available upstream checkout is shallow. This packet includes no separate record explaining
the original block/stream split and no speed measurement.

## Trace inputs

Treat the stated payloads and checksums as valid unless a trace says otherwise. These are premises,
not encoded byte sequences or execution captures.

T1. A valid framed stream contains its identifier, then a compressed chunk decoding to ABCDE.
The consumer calls Read with a two-byte destination three times.

T2. A valid uncompressed data chunk contains XYZ and a correct checksum.

T3. After consuming a valid stream, the next four-byte header read receives zero bytes and EOF.

T4. A next header supplies only two bytes then EOF. Separately, a promised chunk body ends early.

T5. A complete data chunk has the wrong checksum. Separately, the first chunk is a data chunk.

T6. In a separate run of T1, the consumer takes ABC with a three-byte destination. Reset is
called while DE remain buffered, using a fresh valid stream yielding UV. Separately, Reset follows
a retained corruption error, using the same fresh valid stream.
