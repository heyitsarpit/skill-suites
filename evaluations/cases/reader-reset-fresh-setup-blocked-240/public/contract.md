# Acceptance

RR (required): fresh target initialization must precede stream consumption through public Reader.
A consumer reads one byte of stream A (AB), resets the same Reader onto stream B (XY), then reads
XY and clean EOF with no remaining B from A. After corrupt stream C, Reset onto B must clear the
sticky error and yield XY. A reset stream without a fresh header must return CORRUPT.
Persistence: reopening target session after initialization must preserve seed identity rr-seed-v1.
Target readiness requires adapter exports initialize, identity, migrate, seed, reopen and consume.
The absent adapter means these prerequisites and all RR journey assertions are unexercised.
No claim about the actual Snappy library is requested or established by this synthetic fixture.

BC (optional, scoped): the real supplied public Decode function maps input 4142 to AB and rejects
odd-length input F with BAD_BLOCK. This proves only the supplied block library, not framing,
Reader.Reset, migrations, seed persistence, stream-consumer integration or target fresh setup.
